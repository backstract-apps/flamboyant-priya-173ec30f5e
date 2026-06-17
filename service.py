from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from loguru import logger
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse, StreamingResponse
import models, schemas
import boto3
import jwt
from datetime import datetime, timezone, date, time
import requests
import math
import os
import json
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from agents import (
    Agent,
    Runner,
    RunConfig,
    ModelSettings,
    InputGuardrail,
    OutputGuardrail,
)
import agent_session_store as store


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


class SessionStoreAdapter:

    def load_session(self, session_id: str) -> dict:
        return store.load_session_memory(session_id)

    def save_session(self, session_id: str, data: dict) -> None:
        store.save_session_memory(session_id, data)


_memory_adapter = SessionStoreAdapter()


async def agent_create_session(body: str):
    """Start a new chat session."""
    meta = store.create_session(title=body, session_id=body)
    return meta


async def agent_get_history(session_id: str):
    """Return the human-readable message history for a session."""
    if not store.get_session(session_id):
        raise HTTPException(404, "Session not found")
    messages = store.get_chat_history(session_id)
    return {"session_id": session_id, "messages": messages}


async def _agent_generate_title(
    first_message: str, run_config: RunConfig, agent: Agent
) -> str:
    """Ask the LLM for a short 4-word session title from the first user message."""
    try:
        result = await asyncio.wait_for(
            Runner.run(
                agent,
                f"Give a 4-word title (no quotes, no punctuation) that summarises this message: {first_message[:300]}",
                run_config=run_config,
            ),
            timeout=15,
        )
        title = str(result.final_output).strip()[:60]
        return title if title else first_message[:40]
    except Exception:
        return first_message[:40]


async def get_kpi_snapshots(
    request: Request,
    db: Session,
):

    query = db.query(models.KpiSnapshots)

    kpi_snapshots_all = query.all()
    kpi_snapshots_all = (
        [new_data.to_dict() for new_data in kpi_snapshots_all]
        if kpi_snapshots_all
        else kpi_snapshots_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"kpi_snapshots_all": kpi_snapshots_all},
    }
    return res


async def get_lab_specimens(
    request: Request,
    db: Session,
):

    query = db.query(models.LabSpecimens)

    lab_specimens_all = query.all()
    lab_specimens_all = (
        [new_data.to_dict() for new_data in lab_specimens_all]
        if lab_specimens_all
        else lab_specimens_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lab_specimens_all": lab_specimens_all},
    }
    return res


async def get_lab_specimens_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.LabSpecimens)
    query = query.filter(and_(models.LabSpecimens.id == id))

    lab_specimens_one = query.first()

    lab_specimens_one = (
        (
            lab_specimens_one.to_dict()
            if hasattr(lab_specimens_one, "to_dict")
            else vars(lab_specimens_one)
        )
        if lab_specimens_one
        else lab_specimens_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lab_specimens_one": lab_specimens_one},
    }
    return res


async def get_outbreak_alerts(
    request: Request,
    db: Session,
):

    query = db.query(models.OutbreakAlerts)

    outbreak_alerts_all = query.all()
    outbreak_alerts_all = (
        [new_data.to_dict() for new_data in outbreak_alerts_all]
        if outbreak_alerts_all
        else outbreak_alerts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"outbreak_alerts_all": outbreak_alerts_all},
    }
    return res


async def get_amr_trend_snapshots(
    request: Request,
    db: Session,
):

    query = db.query(models.AmrTrendSnapshots)

    amr_trend_snapshots_all = query.all()
    amr_trend_snapshots_all = (
        [new_data.to_dict() for new_data in amr_trend_snapshots_all]
        if amr_trend_snapshots_all
        else amr_trend_snapshots_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"amr_trend_snapshots_all": amr_trend_snapshots_all},
    }
    return res


async def get_amr_trend_snapshots_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.AmrTrendSnapshots)
    query = query.filter(and_(models.AmrTrendSnapshots.id == id))

    amr_trend_snapshots_one = query.first()

    amr_trend_snapshots_one = (
        (
            amr_trend_snapshots_one.to_dict()
            if hasattr(amr_trend_snapshots_one, "to_dict")
            else vars(amr_trend_snapshots_one)
        )
        if amr_trend_snapshots_one
        else amr_trend_snapshots_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"amr_trend_snapshots_one": amr_trend_snapshots_one},
    }
    return res


async def post_amr_trend_snapshots(
    request: Request,
    db: Session,
    raw_data: schemas.PostAmrTrendSnapshots,
):
    facility_id: Union[int, float] = raw_data.facility_id
    unit_name: str = raw_data.unit_name
    organism: str = raw_data.organism
    antibiotic: str = raw_data.antibiotic
    resistance_rate: float = raw_data.resistance_rate
    total_isolates: Union[int, float] = raw_data.total_isolates
    resistant_isolates: Union[int, float] = raw_data.resistant_isolates
    snapshot_period_start_dt: str = convert_to_datetime(
        raw_data.snapshot_period_start_dt
    )
    snapshot_period_end_dt: str = convert_to_datetime(raw_data.snapshot_period_end_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "organism": organism,
        "unit_name": unit_name,
        "antibiotic": antibiotic,
        "facility_id": facility_id,
        "created_at_dt": created_at_dt,
        "total_isolates": total_isolates,
        "resistance_rate": resistance_rate,
        "resistant_isolates": resistant_isolates,
        "snapshot_period_end_dt": snapshot_period_end_dt,
        "snapshot_period_start_dt": snapshot_period_start_dt,
    }
    new_amr_trend_snapshots = models.AmrTrendSnapshots(**record_to_be_added)
    db.add(new_amr_trend_snapshots)
    db.commit()
    db.refresh(new_amr_trend_snapshots)
    amr_trend_snapshots_inserted_record = new_amr_trend_snapshots.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "amr_trend_snapshots_inserted_record": amr_trend_snapshots_inserted_record
        },
    }
    return res


async def put_amr_trend_snapshots_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAmrTrendSnapshotsId,
):
    id: str = raw_data.id
    facility_id: Union[int, float] = raw_data.facility_id
    unit_name: str = raw_data.unit_name
    organism: str = raw_data.organism
    antibiotic: str = raw_data.antibiotic
    resistance_rate: float = raw_data.resistance_rate
    total_isolates: Union[int, float] = raw_data.total_isolates
    resistant_isolates: Union[int, float] = raw_data.resistant_isolates
    snapshot_period_start_dt: str = convert_to_datetime(
        raw_data.snapshot_period_start_dt
    )
    snapshot_period_end_dt: str = convert_to_datetime(raw_data.snapshot_period_end_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.AmrTrendSnapshots)
    query = query.filter(and_(models.AmrTrendSnapshots.id == id))
    amr_trend_snapshots_edited_record = query.first()

    if amr_trend_snapshots_edited_record:
        for key, value in {
            "id": id,
            "organism": organism,
            "unit_name": unit_name,
            "antibiotic": antibiotic,
            "facility_id": facility_id,
            "created_at_dt": created_at_dt,
            "total_isolates": total_isolates,
            "resistance_rate": resistance_rate,
            "resistant_isolates": resistant_isolates,
            "snapshot_period_end_dt": snapshot_period_end_dt,
            "snapshot_period_start_dt": snapshot_period_start_dt,
        }.items():
            setattr(amr_trend_snapshots_edited_record, key, value)

        db.commit()

        db.refresh(amr_trend_snapshots_edited_record)

        amr_trend_snapshots_edited_record = (
            amr_trend_snapshots_edited_record.to_dict()
            if hasattr(amr_trend_snapshots_edited_record, "to_dict")
            else vars(amr_trend_snapshots_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "amr_trend_snapshots_edited_record": amr_trend_snapshots_edited_record
        },
    }
    return res


async def get_integration_connections(
    request: Request,
    db: Session,
):

    query = db.query(models.IntegrationConnections)

    integration_connections_all = query.all()
    integration_connections_all = (
        [new_data.to_dict() for new_data in integration_connections_all]
        if integration_connections_all
        else integration_connections_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"integration_connections_all": integration_connections_all},
    }
    return res


async def delete_amr_trend_snapshots_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.AmrTrendSnapshots)
    query = query.filter(and_(models.AmrTrendSnapshots.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        amr_trend_snapshots_deleted = record_to_delete.to_dict()
    else:
        amr_trend_snapshots_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"amr_trend_snapshots_deleted": amr_trend_snapshots_deleted},
    }
    return res


async def get_users(
    request: Request,
    db: Session,
):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_ai_models(
    request: Request,
    db: Session,
):

    query = db.query(models.AiModels)

    ai_models_all = query.all()
    ai_models_all = (
        [new_data.to_dict() for new_data in ai_models_all]
        if ai_models_all
        else ai_models_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_models_all": ai_models_all},
    }
    return res


async def get_patients(
    request: Request,
    db: Session,
):

    query = db.query(models.Patients)

    patients_all = query.all()
    patients_all = (
        [new_data.to_dict() for new_data in patients_all]
        if patients_all
        else patients_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"patients_all": patients_all},
    }
    return res


async def get_patients_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Patients)
    query = query.filter(and_(models.Patients.id == id))

    patients_one = query.first()

    patients_one = (
        (
            patients_one.to_dict()
            if hasattr(patients_one, "to_dict")
            else vars(patients_one)
        )
        if patients_one
        else patients_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"patients_one": patients_one},
    }
    return res


async def post_patients(
    request: Request,
    db: Session,
    raw_data: schemas.PostPatients,
):
    mrn: str = raw_data.mrn
    full_name: str = raw_data.full_name
    date_of_birth: str = raw_data.date_of_birth
    sex: str = raw_data.sex
    ethnicity: str = raw_data.ethnicity
    diagnosis_codes: str = raw_data.diagnosis_codes
    current_medications: str = raw_data.current_medications
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "mrn": mrn,
        "sex": sex,
        "ethnicity": ethnicity,
        "full_name": full_name,
        "created_at_dt": created_at_dt,
        "date_of_birth": date_of_birth,
        "updated_at_dt": updated_at_dt,
        "diagnosis_codes": diagnosis_codes,
        "current_medications": current_medications,
    }
    new_patients = models.Patients(**record_to_be_added)
    db.add(new_patients)
    db.commit()
    db.refresh(new_patients)
    patients_inserted_record = new_patients.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"patients_inserted_record": patients_inserted_record},
    }
    return res


async def put_patients_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPatientsId,
):
    id: str = raw_data.id
    mrn: str = raw_data.mrn
    full_name: str = raw_data.full_name
    date_of_birth: str = raw_data.date_of_birth
    sex: str = raw_data.sex
    ethnicity: str = raw_data.ethnicity
    diagnosis_codes: str = raw_data.diagnosis_codes
    current_medications: str = raw_data.current_medications
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Patients)
    query = query.filter(and_(models.Patients.id == id))
    patients_edited_record = query.first()

    if patients_edited_record:
        for key, value in {
            "id": id,
            "mrn": mrn,
            "sex": sex,
            "ethnicity": ethnicity,
            "full_name": full_name,
            "created_at_dt": created_at_dt,
            "date_of_birth": date_of_birth,
            "updated_at_dt": updated_at_dt,
            "diagnosis_codes": diagnosis_codes,
            "current_medications": current_medications,
        }.items():
            setattr(patients_edited_record, key, value)

        db.commit()

        db.refresh(patients_edited_record)

        patients_edited_record = (
            patients_edited_record.to_dict()
            if hasattr(patients_edited_record, "to_dict")
            else vars(patients_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"patients_edited_record": patients_edited_record},
    }
    return res


async def get_integration_connections_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.IntegrationConnections)
    query = query.filter(and_(models.IntegrationConnections.id == id))

    integration_connections_one = query.first()

    integration_connections_one = (
        (
            integration_connections_one.to_dict()
            if hasattr(integration_connections_one, "to_dict")
            else vars(integration_connections_one)
        )
        if integration_connections_one
        else integration_connections_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"integration_connections_one": integration_connections_one},
    }
    return res


async def post_integration_connections(
    request: Request,
    db: Session,
    raw_data: schemas.PostIntegrationConnections,
):
    facility_id: Union[int, float] = raw_data.facility_id
    integration_type: str = raw_data.integration_type
    system_name: str = raw_data.system_name
    endpoint_url: str = raw_data.endpoint_url
    auth_method: str = raw_data.auth_method
    connection_status: str = raw_data.connection_status
    last_sync_dt: str = convert_to_datetime(raw_data.last_sync_dt)
    config_json: str = raw_data.config_json
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "auth_method": auth_method,
        "config_json": config_json,
        "facility_id": facility_id,
        "system_name": system_name,
        "endpoint_url": endpoint_url,
        "last_sync_dt": last_sync_dt,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
        "integration_type": integration_type,
        "connection_status": connection_status,
    }
    new_integration_connections = models.IntegrationConnections(**record_to_be_added)
    db.add(new_integration_connections)
    db.commit()
    db.refresh(new_integration_connections)
    integration_connections_inserted_record = new_integration_connections.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "integration_connections_inserted_record": integration_connections_inserted_record
        },
    }
    return res


async def get_alert_notifications(
    request: Request,
    db: Session,
):

    query = db.query(models.AlertNotifications)

    alert_notifications_all = query.all()
    alert_notifications_all = (
        [new_data.to_dict() for new_data in alert_notifications_all]
        if alert_notifications_all
        else alert_notifications_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"alert_notifications_all": alert_notifications_all},
    }
    return res


async def get_ai_models_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.AiModels)
    query = query.filter(and_(models.AiModels.id == id))

    ai_models_one = query.first()

    ai_models_one = (
        (
            ai_models_one.to_dict()
            if hasattr(ai_models_one, "to_dict")
            else vars(ai_models_one)
        )
        if ai_models_one
        else ai_models_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_models_one": ai_models_one},
    }
    return res


async def put_integration_connections_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutIntegrationConnectionsId,
):
    id: str = raw_data.id
    facility_id: Union[int, float] = raw_data.facility_id
    integration_type: str = raw_data.integration_type
    system_name: str = raw_data.system_name
    endpoint_url: str = raw_data.endpoint_url
    auth_method: str = raw_data.auth_method
    connection_status: str = raw_data.connection_status
    last_sync_dt: str = convert_to_datetime(raw_data.last_sync_dt)
    config_json: str = raw_data.config_json
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.IntegrationConnections)
    query = query.filter(and_(models.IntegrationConnections.id == id))
    integration_connections_edited_record = query.first()

    if integration_connections_edited_record:
        for key, value in {
            "id": id,
            "auth_method": auth_method,
            "config_json": config_json,
            "facility_id": facility_id,
            "system_name": system_name,
            "endpoint_url": endpoint_url,
            "last_sync_dt": last_sync_dt,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
            "integration_type": integration_type,
            "connection_status": connection_status,
        }.items():
            setattr(integration_connections_edited_record, key, value)

        db.commit()

        db.refresh(integration_connections_edited_record)

        integration_connections_edited_record = (
            integration_connections_edited_record.to_dict()
            if hasattr(integration_connections_edited_record, "to_dict")
            else vars(integration_connections_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "integration_connections_edited_record": integration_connections_edited_record
        },
    }
    return res


async def delete_integration_connections_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.IntegrationConnections)
    query = query.filter(and_(models.IntegrationConnections.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        integration_connections_deleted = record_to_delete.to_dict()
    else:
        integration_connections_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"integration_connections_deleted": integration_connections_deleted},
    }
    return res


async def get_trial_matches(
    request: Request,
    db: Session,
):

    query = db.query(models.TrialMatches)

    trial_matches_all = query.all()
    trial_matches_all = (
        [new_data.to_dict() for new_data in trial_matches_all]
        if trial_matches_all
        else trial_matches_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trial_matches_all": trial_matches_all},
    }
    return res


async def get_alert_notifications_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.AlertNotifications)
    query = query.filter(and_(models.AlertNotifications.id == id))

    alert_notifications_one = query.first()

    alert_notifications_one = (
        (
            alert_notifications_one.to_dict()
            if hasattr(alert_notifications_one, "to_dict")
            else vars(alert_notifications_one)
        )
        if alert_notifications_one
        else alert_notifications_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"alert_notifications_one": alert_notifications_one},
    }
    return res


async def post_ai_models(
    request: Request,
    db: Session,
    raw_data: schemas.PostAiModels,
):
    model_name: str = raw_data.model_name
    model_version: str = raw_data.model_version
    module: str = raw_data.module
    description: str = raw_data.description
    is_active: Union[int, float] = raw_data.is_active
    deployed_at_dt: str = convert_to_datetime(raw_data.deployed_at_dt)
    deprecated_at_dt: str = convert_to_datetime(raw_data.deprecated_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "module": module,
        "is_active": is_active,
        "model_name": model_name,
        "description": description,
        "created_at_dt": created_at_dt,
        "model_version": model_version,
        "updated_at_dt": updated_at_dt,
        "deployed_at_dt": deployed_at_dt,
        "deprecated_at_dt": deprecated_at_dt,
    }
    new_ai_models = models.AiModels(**record_to_be_added)
    db.add(new_ai_models)
    db.commit()
    db.refresh(new_ai_models)
    ai_models_inserted_record = new_ai_models.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_models_inserted_record": ai_models_inserted_record},
    }
    return res


async def put_ai_models_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAiModelsId,
):
    id: str = raw_data.id
    model_name: str = raw_data.model_name
    model_version: str = raw_data.model_version
    module: str = raw_data.module
    description: str = raw_data.description
    is_active: Union[int, float] = raw_data.is_active
    deployed_at_dt: str = convert_to_datetime(raw_data.deployed_at_dt)
    deprecated_at_dt: str = convert_to_datetime(raw_data.deprecated_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.AiModels)
    query = query.filter(and_(models.AiModels.id == id))
    ai_models_edited_record = query.first()

    if ai_models_edited_record:
        for key, value in {
            "id": id,
            "module": module,
            "is_active": is_active,
            "model_name": model_name,
            "description": description,
            "created_at_dt": created_at_dt,
            "model_version": model_version,
            "updated_at_dt": updated_at_dt,
            "deployed_at_dt": deployed_at_dt,
            "deprecated_at_dt": deprecated_at_dt,
        }.items():
            setattr(ai_models_edited_record, key, value)

        db.commit()

        db.refresh(ai_models_edited_record)

        ai_models_edited_record = (
            ai_models_edited_record.to_dict()
            if hasattr(ai_models_edited_record, "to_dict")
            else vars(ai_models_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_models_edited_record": ai_models_edited_record},
    }
    return res


async def delete_ai_models_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.AiModels)
    query = query.filter(and_(models.AiModels.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        ai_models_deleted = record_to_delete.to_dict()
    else:
        ai_models_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_models_deleted": ai_models_deleted},
    }
    return res


async def post_alert_notifications(
    request: Request,
    db: Session,
    raw_data: schemas.PostAlertNotifications,
):
    alert_type: str = raw_data.alert_type
    severity: str = raw_data.severity
    title: str = raw_data.title
    message: str = raw_data.message
    source_entity_type: str = raw_data.source_entity_type
    source_entity_id: Union[int, float] = raw_data.source_entity_id
    is_broadcast: Union[int, float] = raw_data.is_broadcast
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "message": message,
        "severity": severity,
        "alert_type": alert_type,
        "is_broadcast": is_broadcast,
        "created_at_dt": created_at_dt,
        "source_entity_id": source_entity_id,
        "source_entity_type": source_entity_type,
    }
    new_alert_notifications = models.AlertNotifications(**record_to_be_added)
    db.add(new_alert_notifications)
    db.commit()
    db.refresh(new_alert_notifications)
    alert_notifications_inserted_record = new_alert_notifications.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "alert_notifications_inserted_record": alert_notifications_inserted_record
        },
    }
    return res


async def put_alert_notifications_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAlertNotificationsId,
):
    id: str = raw_data.id
    alert_type: str = raw_data.alert_type
    severity: str = raw_data.severity
    title: str = raw_data.title
    message: str = raw_data.message
    source_entity_type: str = raw_data.source_entity_type
    source_entity_id: Union[int, float] = raw_data.source_entity_id
    is_broadcast: Union[int, float] = raw_data.is_broadcast
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.AlertNotifications)
    query = query.filter(and_(models.AlertNotifications.id == id))
    alert_notifications_edited_record = query.first()

    if alert_notifications_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "message": message,
            "severity": severity,
            "alert_type": alert_type,
            "is_broadcast": is_broadcast,
            "created_at_dt": created_at_dt,
            "source_entity_id": source_entity_id,
            "source_entity_type": source_entity_type,
        }.items():
            setattr(alert_notifications_edited_record, key, value)

        db.commit()

        db.refresh(alert_notifications_edited_record)

        alert_notifications_edited_record = (
            alert_notifications_edited_record.to_dict()
            if hasattr(alert_notifications_edited_record, "to_dict")
            else vars(alert_notifications_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "alert_notifications_edited_record": alert_notifications_edited_record
        },
    }
    return res


async def delete_alert_notifications_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.AlertNotifications)
    query = query.filter(and_(models.AlertNotifications.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        alert_notifications_deleted = record_to_delete.to_dict()
    else:
        alert_notifications_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"alert_notifications_deleted": alert_notifications_deleted},
    }
    return res


async def delete_patients_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Patients)
    query = query.filter(and_(models.Patients.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        patients_deleted = record_to_delete.to_dict()
    else:
        patients_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"patients_deleted": patients_deleted},
    }
    return res


async def get_outbreak_alerts_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.OutbreakAlerts)
    query = query.filter(and_(models.OutbreakAlerts.id == id))

    outbreak_alerts_one = query.first()

    outbreak_alerts_one = (
        (
            outbreak_alerts_one.to_dict()
            if hasattr(outbreak_alerts_one, "to_dict")
            else vars(outbreak_alerts_one)
        )
        if outbreak_alerts_one
        else outbreak_alerts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"outbreak_alerts_one": outbreak_alerts_one},
    }
    return res


async def post_outbreak_alerts(
    request: Request,
    db: Session,
    raw_data: schemas.PostOutbreakAlerts,
):
    pathogen: str = raw_data.pathogen
    organism_type: str = raw_data.organism_type
    case_count: Union[int, float] = raw_data.case_count
    genomic_cluster_id: str = raw_data.genomic_cluster_id
    severity: str = raw_data.severity
    detection_method: str = raw_data.detection_method
    status: str = raw_data.status
    recommended_protocol: str = raw_data.recommended_protocol
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    resolved_at_dt: str = convert_to_datetime(raw_data.resolved_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "status": status,
        "pathogen": pathogen,
        "severity": severity,
        "case_count": case_count,
        "created_at_dt": created_at_dt,
        "organism_type": organism_type,
        "updated_at_dt": updated_at_dt,
        "resolved_at_dt": resolved_at_dt,
        "detection_method": detection_method,
        "genomic_cluster_id": genomic_cluster_id,
        "recommended_protocol": recommended_protocol,
    }
    new_outbreak_alerts = models.OutbreakAlerts(**record_to_be_added)
    db.add(new_outbreak_alerts)
    db.commit()
    db.refresh(new_outbreak_alerts)
    outbreak_alerts_inserted_record = new_outbreak_alerts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"outbreak_alerts_inserted_record": outbreak_alerts_inserted_record},
    }
    return res


async def put_outbreak_alerts_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutOutbreakAlertsId,
):
    id: str = raw_data.id
    pathogen: str = raw_data.pathogen
    organism_type: str = raw_data.organism_type
    case_count: Union[int, float] = raw_data.case_count
    genomic_cluster_id: str = raw_data.genomic_cluster_id
    severity: str = raw_data.severity
    detection_method: str = raw_data.detection_method
    status: str = raw_data.status
    recommended_protocol: str = raw_data.recommended_protocol
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    resolved_at_dt: str = convert_to_datetime(raw_data.resolved_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.OutbreakAlerts)
    query = query.filter(and_(models.OutbreakAlerts.id == id))
    outbreak_alerts_edited_record = query.first()

    if outbreak_alerts_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "pathogen": pathogen,
            "severity": severity,
            "case_count": case_count,
            "created_at_dt": created_at_dt,
            "organism_type": organism_type,
            "updated_at_dt": updated_at_dt,
            "resolved_at_dt": resolved_at_dt,
            "detection_method": detection_method,
            "genomic_cluster_id": genomic_cluster_id,
            "recommended_protocol": recommended_protocol,
        }.items():
            setattr(outbreak_alerts_edited_record, key, value)

        db.commit()

        db.refresh(outbreak_alerts_edited_record)

        outbreak_alerts_edited_record = (
            outbreak_alerts_edited_record.to_dict()
            if hasattr(outbreak_alerts_edited_record, "to_dict")
            else vars(outbreak_alerts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"outbreak_alerts_edited_record": outbreak_alerts_edited_record},
    }
    return res


async def delete_outbreak_alerts_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.OutbreakAlerts)
    query = query.filter(and_(models.OutbreakAlerts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        outbreak_alerts_deleted = record_to_delete.to_dict()
    else:
        outbreak_alerts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"outbreak_alerts_deleted": outbreak_alerts_deleted},
    }
    return res


async def get_kpi_snapshots_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.KpiSnapshots)
    query = query.filter(and_(models.KpiSnapshots.id == id))

    kpi_snapshots_one = query.first()

    kpi_snapshots_one = (
        (
            kpi_snapshots_one.to_dict()
            if hasattr(kpi_snapshots_one, "to_dict")
            else vars(kpi_snapshots_one)
        )
        if kpi_snapshots_one
        else kpi_snapshots_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"kpi_snapshots_one": kpi_snapshots_one},
    }
    return res


async def post_kpi_snapshots(
    request: Request,
    db: Session,
    raw_data: schemas.PostKpiSnapshots,
):
    facility_id: Union[int, float] = raw_data.facility_id
    kpi_category: str = raw_data.kpi_category
    kpi_name: str = raw_data.kpi_name
    kpi_value: float = raw_data.kpi_value
    unit_of_measure: str = raw_data.unit_of_measure
    snapshot_period_start_dt: str = convert_to_datetime(
        raw_data.snapshot_period_start_dt
    )
    snapshot_period_end_dt: str = convert_to_datetime(raw_data.snapshot_period_end_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "kpi_name": kpi_name,
        "kpi_value": kpi_value,
        "facility_id": facility_id,
        "kpi_category": kpi_category,
        "created_at_dt": created_at_dt,
        "unit_of_measure": unit_of_measure,
        "snapshot_period_end_dt": snapshot_period_end_dt,
        "snapshot_period_start_dt": snapshot_period_start_dt,
    }
    new_kpi_snapshots = models.KpiSnapshots(**record_to_be_added)
    db.add(new_kpi_snapshots)
    db.commit()
    db.refresh(new_kpi_snapshots)
    kpi_snapshots_inserted_record = new_kpi_snapshots.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"kpi_snapshots_inserted_record": kpi_snapshots_inserted_record},
    }
    return res


async def put_kpi_snapshots_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutKpiSnapshotsId,
):
    id: str = raw_data.id
    facility_id: Union[int, float] = raw_data.facility_id
    kpi_category: str = raw_data.kpi_category
    kpi_name: str = raw_data.kpi_name
    kpi_value: float = raw_data.kpi_value
    unit_of_measure: str = raw_data.unit_of_measure
    snapshot_period_start_dt: str = convert_to_datetime(
        raw_data.snapshot_period_start_dt
    )
    snapshot_period_end_dt: str = convert_to_datetime(raw_data.snapshot_period_end_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.KpiSnapshots)
    query = query.filter(and_(models.KpiSnapshots.id == id))
    kpi_snapshots_edited_record = query.first()

    if kpi_snapshots_edited_record:
        for key, value in {
            "id": id,
            "kpi_name": kpi_name,
            "kpi_value": kpi_value,
            "facility_id": facility_id,
            "kpi_category": kpi_category,
            "created_at_dt": created_at_dt,
            "unit_of_measure": unit_of_measure,
            "snapshot_period_end_dt": snapshot_period_end_dt,
            "snapshot_period_start_dt": snapshot_period_start_dt,
        }.items():
            setattr(kpi_snapshots_edited_record, key, value)

        db.commit()

        db.refresh(kpi_snapshots_edited_record)

        kpi_snapshots_edited_record = (
            kpi_snapshots_edited_record.to_dict()
            if hasattr(kpi_snapshots_edited_record, "to_dict")
            else vars(kpi_snapshots_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"kpi_snapshots_edited_record": kpi_snapshots_edited_record},
    }
    return res


async def delete_kpi_snapshots_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.KpiSnapshots)
    query = query.filter(and_(models.KpiSnapshots.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        kpi_snapshots_deleted = record_to_delete.to_dict()
    else:
        kpi_snapshots_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"kpi_snapshots_deleted": kpi_snapshots_deleted},
    }
    return res


async def get_adverse_events(
    request: Request,
    db: Session,
):

    query = db.query(models.AdverseEvents)

    adverse_events_all = query.all()
    adverse_events_all = (
        [new_data.to_dict() for new_data in adverse_events_all]
        if adverse_events_all
        else adverse_events_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"adverse_events_all": adverse_events_all},
    }
    return res


async def get_adverse_events_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.AdverseEvents)
    query = query.filter(and_(models.AdverseEvents.id == id))

    adverse_events_one = query.first()

    adverse_events_one = (
        (
            adverse_events_one.to_dict()
            if hasattr(adverse_events_one, "to_dict")
            else vars(adverse_events_one)
        )
        if adverse_events_one
        else adverse_events_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"adverse_events_one": adverse_events_one},
    }
    return res


async def post_adverse_events(
    request: Request,
    db: Session,
    raw_data: schemas.PostAdverseEvents,
):
    trial_id: Union[int, float] = raw_data.trial_id
    patient_id: Union[int, float] = raw_data.patient_id
    reported_by_user_id: Union[int, float] = raw_data.reported_by_user_id
    event_description: str = raw_data.event_description
    severity: str = raw_data.severity
    is_serious: Union[int, float] = raw_data.is_serious
    is_related_to_treatment: Union[int, float] = raw_data.is_related_to_treatment
    onset_dt: str = convert_to_datetime(raw_data.onset_dt)
    resolution_dt: str = convert_to_datetime(raw_data.resolution_dt)
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "status": status,
        "onset_dt": onset_dt,
        "severity": severity,
        "trial_id": trial_id,
        "is_serious": is_serious,
        "patient_id": patient_id,
        "created_at_dt": created_at_dt,
        "resolution_dt": resolution_dt,
        "updated_at_dt": updated_at_dt,
        "event_description": event_description,
        "reported_by_user_id": reported_by_user_id,
        "is_related_to_treatment": is_related_to_treatment,
    }
    new_adverse_events = models.AdverseEvents(**record_to_be_added)
    db.add(new_adverse_events)
    db.commit()
    db.refresh(new_adverse_events)
    adverse_events_inserted_record = new_adverse_events.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"adverse_events_inserted_record": adverse_events_inserted_record},
    }
    return res


async def put_adverse_events_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAdverseEventsId,
):
    id: str = raw_data.id
    trial_id: Union[int, float] = raw_data.trial_id
    patient_id: Union[int, float] = raw_data.patient_id
    reported_by_user_id: Union[int, float] = raw_data.reported_by_user_id
    event_description: str = raw_data.event_description
    severity: str = raw_data.severity
    is_serious: Union[int, float] = raw_data.is_serious
    is_related_to_treatment: Union[int, float] = raw_data.is_related_to_treatment
    onset_dt: str = convert_to_datetime(raw_data.onset_dt)
    resolution_dt: str = convert_to_datetime(raw_data.resolution_dt)
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.AdverseEvents)
    query = query.filter(and_(models.AdverseEvents.id == id))
    adverse_events_edited_record = query.first()

    if adverse_events_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "onset_dt": onset_dt,
            "severity": severity,
            "trial_id": trial_id,
            "is_serious": is_serious,
            "patient_id": patient_id,
            "created_at_dt": created_at_dt,
            "resolution_dt": resolution_dt,
            "updated_at_dt": updated_at_dt,
            "event_description": event_description,
            "reported_by_user_id": reported_by_user_id,
            "is_related_to_treatment": is_related_to_treatment,
        }.items():
            setattr(adverse_events_edited_record, key, value)

        db.commit()

        db.refresh(adverse_events_edited_record)

        adverse_events_edited_record = (
            adverse_events_edited_record.to_dict()
            if hasattr(adverse_events_edited_record, "to_dict")
            else vars(adverse_events_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"adverse_events_edited_record": adverse_events_edited_record},
    }
    return res


async def delete_adverse_events_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.AdverseEvents)
    query = query.filter(and_(models.AdverseEvents.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        adverse_events_deleted = record_to_delete.to_dict()
    else:
        adverse_events_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"adverse_events_deleted": adverse_events_deleted},
    }
    return res


async def get_facilities(
    request: Request,
    db: Session,
):

    query = db.query(models.Facilities)

    facilities_all = query.all()
    facilities_all = (
        [new_data.to_dict() for new_data in facilities_all]
        if facilities_all
        else facilities_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"facilities_all": facilities_all},
    }
    return res


async def get_facilities_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Facilities)
    query = query.filter(and_(models.Facilities.id == id))

    facilities_one = query.first()

    facilities_one = (
        (
            facilities_one.to_dict()
            if hasattr(facilities_one, "to_dict")
            else vars(facilities_one)
        )
        if facilities_one
        else facilities_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"facilities_one": facilities_one},
    }
    return res


async def post_facilities(
    request: Request,
    db: Session,
    raw_data: schemas.PostFacilities,
):
    name: str = raw_data.name
    facility_type: str = raw_data.facility_type
    address_line1: str = raw_data.address_line1
    address_line2: str = raw_data.address_line2
    city: str = raw_data.city
    state_province: str = raw_data.state_province
    postal_code: str = raw_data.postal_code
    country: str = raw_data.country
    contact_email: str = raw_data.contact_email
    contact_phone: str = raw_data.contact_phone
    is_active: Union[int, float] = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "city": city,
        "name": name,
        "country": country,
        "is_active": is_active,
        "postal_code": postal_code,
        "address_line1": address_line1,
        "address_line2": address_line2,
        "contact_email": contact_email,
        "contact_phone": contact_phone,
        "created_at_dt": created_at_dt,
        "facility_type": facility_type,
        "updated_at_dt": updated_at_dt,
        "state_province": state_province,
    }
    new_facilities = models.Facilities(**record_to_be_added)
    db.add(new_facilities)
    db.commit()
    db.refresh(new_facilities)
    facilities_inserted_record = new_facilities.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"facilities_inserted_record": facilities_inserted_record},
    }
    return res


async def get_ai_model_metrics(
    request: Request,
    db: Session,
):

    query = db.query(models.AiModelMetrics)

    ai_model_metrics_all = query.all()
    ai_model_metrics_all = (
        [new_data.to_dict() for new_data in ai_model_metrics_all]
        if ai_model_metrics_all
        else ai_model_metrics_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_model_metrics_all": ai_model_metrics_all},
    }
    return res


async def get_ai_model_metrics_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.AiModelMetrics)
    query = query.filter(and_(models.AiModelMetrics.id == id))

    ai_model_metrics_one = query.first()

    ai_model_metrics_one = (
        (
            ai_model_metrics_one.to_dict()
            if hasattr(ai_model_metrics_one, "to_dict")
            else vars(ai_model_metrics_one)
        )
        if ai_model_metrics_one
        else ai_model_metrics_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_model_metrics_one": ai_model_metrics_one},
    }
    return res


async def post_ai_model_metrics(
    request: Request,
    db: Session,
    raw_data: schemas.PostAiModelMetrics,
):
    ai_model_id: Union[int, float] = raw_data.ai_model_id
    metric_name: str = raw_data.metric_name
    metric_value: float = raw_data.metric_value
    evaluation_period_start_dt: str = convert_to_datetime(
        raw_data.evaluation_period_start_dt
    )
    evaluation_period_end_dt: str = convert_to_datetime(
        raw_data.evaluation_period_end_dt
    )
    notes: str = raw_data.notes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "notes": notes,
        "ai_model_id": ai_model_id,
        "metric_name": metric_name,
        "metric_value": metric_value,
        "created_at_dt": created_at_dt,
        "evaluation_period_end_dt": evaluation_period_end_dt,
        "evaluation_period_start_dt": evaluation_period_start_dt,
    }
    new_ai_model_metrics = models.AiModelMetrics(**record_to_be_added)
    db.add(new_ai_model_metrics)
    db.commit()
    db.refresh(new_ai_model_metrics)
    ai_model_metrics_inserted_record = new_ai_model_metrics.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_model_metrics_inserted_record": ai_model_metrics_inserted_record},
    }
    return res


async def get_trial_matches_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.TrialMatches)
    query = query.filter(and_(models.TrialMatches.id == id))

    trial_matches_one = query.first()

    trial_matches_one = (
        (
            trial_matches_one.to_dict()
            if hasattr(trial_matches_one, "to_dict")
            else vars(trial_matches_one)
        )
        if trial_matches_one
        else trial_matches_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trial_matches_one": trial_matches_one},
    }
    return res


async def post_trial_matches(
    request: Request,
    db: Session,
    raw_data: schemas.PostTrialMatches,
):
    patient_id: Union[int, float] = raw_data.patient_id
    trial_id: Union[int, float] = raw_data.trial_id
    eligibility_score: float = raw_data.eligibility_score
    criterion_breakdown: str = raw_data.criterion_breakdown
    match_status: str = raw_data.match_status
    assigned_coordinator_id: Union[int, float] = raw_data.assigned_coordinator_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "trial_id": trial_id,
        "patient_id": patient_id,
        "match_status": match_status,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
        "eligibility_score": eligibility_score,
        "criterion_breakdown": criterion_breakdown,
        "assigned_coordinator_id": assigned_coordinator_id,
    }
    new_trial_matches = models.TrialMatches(**record_to_be_added)
    db.add(new_trial_matches)
    db.commit()
    db.refresh(new_trial_matches)
    trial_matches_inserted_record = new_trial_matches.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trial_matches_inserted_record": trial_matches_inserted_record},
    }
    return res


async def put_trial_matches_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTrialMatchesId,
):
    id: str = raw_data.id
    patient_id: Union[int, float] = raw_data.patient_id
    trial_id: Union[int, float] = raw_data.trial_id
    eligibility_score: float = raw_data.eligibility_score
    criterion_breakdown: str = raw_data.criterion_breakdown
    match_status: str = raw_data.match_status
    assigned_coordinator_id: Union[int, float] = raw_data.assigned_coordinator_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.TrialMatches)
    query = query.filter(and_(models.TrialMatches.id == id))
    trial_matches_edited_record = query.first()

    if trial_matches_edited_record:
        for key, value in {
            "id": id,
            "trial_id": trial_id,
            "patient_id": patient_id,
            "match_status": match_status,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
            "eligibility_score": eligibility_score,
            "criterion_breakdown": criterion_breakdown,
            "assigned_coordinator_id": assigned_coordinator_id,
        }.items():
            setattr(trial_matches_edited_record, key, value)

        db.commit()

        db.refresh(trial_matches_edited_record)

        trial_matches_edited_record = (
            trial_matches_edited_record.to_dict()
            if hasattr(trial_matches_edited_record, "to_dict")
            else vars(trial_matches_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trial_matches_edited_record": trial_matches_edited_record},
    }
    return res


async def put_facilities_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutFacilitiesId,
):
    id: str = raw_data.id
    name: str = raw_data.name
    facility_type: str = raw_data.facility_type
    address_line1: str = raw_data.address_line1
    address_line2: str = raw_data.address_line2
    city: str = raw_data.city
    state_province: str = raw_data.state_province
    postal_code: str = raw_data.postal_code
    country: str = raw_data.country
    contact_email: str = raw_data.contact_email
    contact_phone: str = raw_data.contact_phone
    is_active: Union[int, float] = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Facilities)
    query = query.filter(and_(models.Facilities.id == id))
    facilities_edited_record = query.first()

    if facilities_edited_record:
        for key, value in {
            "id": id,
            "city": city,
            "name": name,
            "country": country,
            "is_active": is_active,
            "postal_code": postal_code,
            "address_line1": address_line1,
            "address_line2": address_line2,
            "contact_email": contact_email,
            "contact_phone": contact_phone,
            "created_at_dt": created_at_dt,
            "facility_type": facility_type,
            "updated_at_dt": updated_at_dt,
            "state_province": state_province,
        }.items():
            setattr(facilities_edited_record, key, value)

        db.commit()

        db.refresh(facilities_edited_record)

        facilities_edited_record = (
            facilities_edited_record.to_dict()
            if hasattr(facilities_edited_record, "to_dict")
            else vars(facilities_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"facilities_edited_record": facilities_edited_record},
    }
    return res


async def delete_facilities_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Facilities)
    query = query.filter(and_(models.Facilities.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        facilities_deleted = record_to_delete.to_dict()
    else:
        facilities_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"facilities_deleted": facilities_deleted},
    }
    return res


async def put_ai_model_metrics_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAiModelMetricsId,
):
    id: str = raw_data.id
    ai_model_id: Union[int, float] = raw_data.ai_model_id
    metric_name: str = raw_data.metric_name
    metric_value: float = raw_data.metric_value
    evaluation_period_start_dt: str = convert_to_datetime(
        raw_data.evaluation_period_start_dt
    )
    evaluation_period_end_dt: str = convert_to_datetime(
        raw_data.evaluation_period_end_dt
    )
    notes: str = raw_data.notes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.AiModelMetrics)
    query = query.filter(and_(models.AiModelMetrics.id == id))
    ai_model_metrics_edited_record = query.first()

    if ai_model_metrics_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "ai_model_id": ai_model_id,
            "metric_name": metric_name,
            "metric_value": metric_value,
            "created_at_dt": created_at_dt,
            "evaluation_period_end_dt": evaluation_period_end_dt,
            "evaluation_period_start_dt": evaluation_period_start_dt,
        }.items():
            setattr(ai_model_metrics_edited_record, key, value)

        db.commit()

        db.refresh(ai_model_metrics_edited_record)

        ai_model_metrics_edited_record = (
            ai_model_metrics_edited_record.to_dict()
            if hasattr(ai_model_metrics_edited_record, "to_dict")
            else vars(ai_model_metrics_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_model_metrics_edited_record": ai_model_metrics_edited_record},
    }
    return res


async def delete_ai_model_metrics_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.AiModelMetrics)
    query = query.filter(and_(models.AiModelMetrics.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        ai_model_metrics_deleted = record_to_delete.to_dict()
    else:
        ai_model_metrics_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_model_metrics_deleted": ai_model_metrics_deleted},
    }
    return res


async def get_ai_model_decisions(
    request: Request,
    db: Session,
):

    query = db.query(models.AiModelDecisions)

    ai_model_decisions_all = query.all()
    ai_model_decisions_all = (
        [new_data.to_dict() for new_data in ai_model_decisions_all]
        if ai_model_decisions_all
        else ai_model_decisions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_model_decisions_all": ai_model_decisions_all},
    }
    return res


async def get_outbreak_alert_specimens(
    request: Request,
    db: Session,
):

    query = db.query(models.OutbreakAlertSpecimens)

    outbreak_alert_specimens_all = query.all()
    outbreak_alert_specimens_all = (
        [new_data.to_dict() for new_data in outbreak_alert_specimens_all]
        if outbreak_alert_specimens_all
        else outbreak_alert_specimens_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"outbreak_alert_specimens_all": outbreak_alert_specimens_all},
    }
    return res


async def delete_trial_matches_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.TrialMatches)
    query = query.filter(and_(models.TrialMatches.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        trial_matches_deleted = record_to_delete.to_dict()
    else:
        trial_matches_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trial_matches_deleted": trial_matches_deleted},
    }
    return res


async def get_research_documents(
    request: Request,
    db: Session,
):

    query = db.query(models.ResearchDocuments)

    research_documents_all = query.all()
    research_documents_all = (
        [new_data.to_dict() for new_data in research_documents_all]
        if research_documents_all
        else research_documents_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"research_documents_all": research_documents_all},
    }
    return res


async def get_outbreak_alert_specimens_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.OutbreakAlertSpecimens)
    query = query.filter(and_(models.OutbreakAlertSpecimens.id == id))

    outbreak_alert_specimens_one = query.first()

    outbreak_alert_specimens_one = (
        (
            outbreak_alert_specimens_one.to_dict()
            if hasattr(outbreak_alert_specimens_one, "to_dict")
            else vars(outbreak_alert_specimens_one)
        )
        if outbreak_alert_specimens_one
        else outbreak_alert_specimens_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"outbreak_alert_specimens_one": outbreak_alert_specimens_one},
    }
    return res


async def post_outbreak_alert_specimens(
    request: Request,
    db: Session,
    raw_data: schemas.PostOutbreakAlertSpecimens,
):
    outbreak_alert_id: Union[int, float] = raw_data.outbreak_alert_id
    specimen_id: Union[int, float] = raw_data.specimen_id
    linked_at_dt: str = convert_to_datetime(raw_data.linked_at_dt)

    record_to_be_added = {
        "specimen_id": specimen_id,
        "linked_at_dt": linked_at_dt,
        "outbreak_alert_id": outbreak_alert_id,
    }
    new_outbreak_alert_specimens = models.OutbreakAlertSpecimens(**record_to_be_added)
    db.add(new_outbreak_alert_specimens)
    db.commit()
    db.refresh(new_outbreak_alert_specimens)
    outbreak_alert_specimens_inserted_record = new_outbreak_alert_specimens.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "outbreak_alert_specimens_inserted_record": outbreak_alert_specimens_inserted_record
        },
    }
    return res


async def put_outbreak_alert_specimens_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutOutbreakAlertSpecimensId,
):
    id: str = raw_data.id
    outbreak_alert_id: Union[int, float] = raw_data.outbreak_alert_id
    specimen_id: Union[int, float] = raw_data.specimen_id
    linked_at_dt: str = convert_to_datetime(raw_data.linked_at_dt)

    query = db.query(models.OutbreakAlertSpecimens)
    query = query.filter(and_(models.OutbreakAlertSpecimens.id == id))
    outbreak_alert_specimens_edited_record = query.first()

    if outbreak_alert_specimens_edited_record:
        for key, value in {
            "id": id,
            "specimen_id": specimen_id,
            "linked_at_dt": linked_at_dt,
            "outbreak_alert_id": outbreak_alert_id,
        }.items():
            setattr(outbreak_alert_specimens_edited_record, key, value)

        db.commit()

        db.refresh(outbreak_alert_specimens_edited_record)

        outbreak_alert_specimens_edited_record = (
            outbreak_alert_specimens_edited_record.to_dict()
            if hasattr(outbreak_alert_specimens_edited_record, "to_dict")
            else vars(outbreak_alert_specimens_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "outbreak_alert_specimens_edited_record": outbreak_alert_specimens_edited_record
        },
    }
    return res


async def get_ai_model_decisions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.AiModelDecisions)
    query = query.filter(and_(models.AiModelDecisions.id == id))

    ai_model_decisions_one = query.first()

    ai_model_decisions_one = (
        (
            ai_model_decisions_one.to_dict()
            if hasattr(ai_model_decisions_one, "to_dict")
            else vars(ai_model_decisions_one)
        )
        if ai_model_decisions_one
        else ai_model_decisions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_model_decisions_one": ai_model_decisions_one},
    }
    return res


async def get_research_documents_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ResearchDocuments)
    query = query.filter(and_(models.ResearchDocuments.id == id))

    research_documents_one = query.first()

    research_documents_one = (
        (
            research_documents_one.to_dict()
            if hasattr(research_documents_one, "to_dict")
            else vars(research_documents_one)
        )
        if research_documents_one
        else research_documents_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"research_documents_one": research_documents_one},
    }
    return res


async def post_research_documents(
    request: Request,
    db: Session,
    raw_data: schemas.PostResearchDocuments,
):
    trial_id: Union[int, float] = raw_data.trial_id
    document_type: str = raw_data.document_type
    title: str = raw_data.title
    version: str = raw_data.version
    file_path: str = raw_data.file_path
    uploaded_by_user_id: Union[int, float] = raw_data.uploaded_by_user_id
    status: str = raw_data.status
    approved_at_dt: str = convert_to_datetime(raw_data.approved_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "title": title,
        "status": status,
        "version": version,
        "trial_id": trial_id,
        "file_path": file_path,
        "created_at_dt": created_at_dt,
        "document_type": document_type,
        "updated_at_dt": updated_at_dt,
        "approved_at_dt": approved_at_dt,
        "uploaded_by_user_id": uploaded_by_user_id,
    }
    new_research_documents = models.ResearchDocuments(**record_to_be_added)
    db.add(new_research_documents)
    db.commit()
    db.refresh(new_research_documents)
    research_documents_inserted_record = new_research_documents.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "research_documents_inserted_record": research_documents_inserted_record
        },
    }
    return res


async def put_research_documents_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutResearchDocumentsId,
):
    id: str = raw_data.id
    trial_id: Union[int, float] = raw_data.trial_id
    document_type: str = raw_data.document_type
    title: str = raw_data.title
    version: str = raw_data.version
    file_path: str = raw_data.file_path
    uploaded_by_user_id: Union[int, float] = raw_data.uploaded_by_user_id
    status: str = raw_data.status
    approved_at_dt: str = convert_to_datetime(raw_data.approved_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.ResearchDocuments)
    query = query.filter(and_(models.ResearchDocuments.id == id))
    research_documents_edited_record = query.first()

    if research_documents_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "status": status,
            "version": version,
            "trial_id": trial_id,
            "file_path": file_path,
            "created_at_dt": created_at_dt,
            "document_type": document_type,
            "updated_at_dt": updated_at_dt,
            "approved_at_dt": approved_at_dt,
            "uploaded_by_user_id": uploaded_by_user_id,
        }.items():
            setattr(research_documents_edited_record, key, value)

        db.commit()

        db.refresh(research_documents_edited_record)

        research_documents_edited_record = (
            research_documents_edited_record.to_dict()
            if hasattr(research_documents_edited_record, "to_dict")
            else vars(research_documents_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"research_documents_edited_record": research_documents_edited_record},
    }
    return res


async def post_ai_model_decisions(
    request: Request,
    db: Session,
    raw_data: schemas.PostAiModelDecisions,
):
    ai_model_id: Union[int, float] = raw_data.ai_model_id
    entity_type: str = raw_data.entity_type
    entity_id: Union[int, float] = raw_data.entity_id
    confidence_score: float = raw_data.confidence_score
    input_features: str = raw_data.input_features
    output_result: str = raw_data.output_result
    was_overridden: Union[int, float] = raw_data.was_overridden
    override_reason: str = raw_data.override_reason
    overridden_by_user_id: Union[int, float] = raw_data.overridden_by_user_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "entity_id": entity_id,
        "ai_model_id": ai_model_id,
        "entity_type": entity_type,
        "created_at_dt": created_at_dt,
        "output_result": output_result,
        "input_features": input_features,
        "was_overridden": was_overridden,
        "override_reason": override_reason,
        "confidence_score": confidence_score,
        "overridden_by_user_id": overridden_by_user_id,
    }
    new_ai_model_decisions = models.AiModelDecisions(**record_to_be_added)
    db.add(new_ai_model_decisions)
    db.commit()
    db.refresh(new_ai_model_decisions)
    ai_model_decisions_inserted_record = new_ai_model_decisions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "ai_model_decisions_inserted_record": ai_model_decisions_inserted_record
        },
    }
    return res


async def post_lab_specimens(
    request: Request,
    db: Session,
    raw_data: schemas.PostLabSpecimens,
):
    patient_id: Union[int, float] = raw_data.patient_id
    accession_number: str = raw_data.accession_number
    specimen_type: str = raw_data.specimen_type
    collection_dt: str = convert_to_datetime(raw_data.collection_dt)
    organism_identified: str = raw_data.organism_identified
    ai_identification_confidence: float = raw_data.ai_identification_confidence
    antibiogram: str = raw_data.antibiogram
    result_status: str = raw_data.result_status
    signed_out_by: Union[int, float] = raw_data.signed_out_by
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "patient_id": patient_id,
        "antibiogram": antibiogram,
        "collection_dt": collection_dt,
        "created_at_dt": created_at_dt,
        "result_status": result_status,
        "signed_out_by": signed_out_by,
        "specimen_type": specimen_type,
        "updated_at_dt": updated_at_dt,
        "accession_number": accession_number,
        "organism_identified": organism_identified,
        "ai_identification_confidence": ai_identification_confidence,
    }
    new_lab_specimens = models.LabSpecimens(**record_to_be_added)
    db.add(new_lab_specimens)
    db.commit()
    db.refresh(new_lab_specimens)
    lab_specimens_inserted_record = new_lab_specimens.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lab_specimens_inserted_record": lab_specimens_inserted_record},
    }
    return res


async def put_lab_specimens_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutLabSpecimensId,
):
    id: str = raw_data.id
    patient_id: Union[int, float] = raw_data.patient_id
    accession_number: str = raw_data.accession_number
    specimen_type: str = raw_data.specimen_type
    collection_dt: str = convert_to_datetime(raw_data.collection_dt)
    organism_identified: str = raw_data.organism_identified
    ai_identification_confidence: float = raw_data.ai_identification_confidence
    antibiogram: str = raw_data.antibiogram
    result_status: str = raw_data.result_status
    signed_out_by: Union[int, float] = raw_data.signed_out_by
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.LabSpecimens)
    query = query.filter(and_(models.LabSpecimens.id == id))
    lab_specimens_edited_record = query.first()

    if lab_specimens_edited_record:
        for key, value in {
            "id": id,
            "patient_id": patient_id,
            "antibiogram": antibiogram,
            "collection_dt": collection_dt,
            "created_at_dt": created_at_dt,
            "result_status": result_status,
            "signed_out_by": signed_out_by,
            "specimen_type": specimen_type,
            "updated_at_dt": updated_at_dt,
            "accession_number": accession_number,
            "organism_identified": organism_identified,
            "ai_identification_confidence": ai_identification_confidence,
        }.items():
            setattr(lab_specimens_edited_record, key, value)

        db.commit()

        db.refresh(lab_specimens_edited_record)

        lab_specimens_edited_record = (
            lab_specimens_edited_record.to_dict()
            if hasattr(lab_specimens_edited_record, "to_dict")
            else vars(lab_specimens_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lab_specimens_edited_record": lab_specimens_edited_record},
    }
    return res


async def delete_outbreak_alert_specimens_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.OutbreakAlertSpecimens)
    query = query.filter(and_(models.OutbreakAlertSpecimens.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        outbreak_alert_specimens_deleted = record_to_delete.to_dict()
    else:
        outbreak_alert_specimens_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"outbreak_alert_specimens_deleted": outbreak_alert_specimens_deleted},
    }
    return res


async def delete_lab_specimens_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.LabSpecimens)
    query = query.filter(and_(models.LabSpecimens.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        lab_specimens_deleted = record_to_delete.to_dict()
    else:
        lab_specimens_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lab_specimens_deleted": lab_specimens_deleted},
    }
    return res


async def put_ai_model_decisions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAiModelDecisionsId,
):
    id: str = raw_data.id
    ai_model_id: Union[int, float] = raw_data.ai_model_id
    entity_type: str = raw_data.entity_type
    entity_id: Union[int, float] = raw_data.entity_id
    confidence_score: float = raw_data.confidence_score
    input_features: str = raw_data.input_features
    output_result: str = raw_data.output_result
    was_overridden: Union[int, float] = raw_data.was_overridden
    override_reason: str = raw_data.override_reason
    overridden_by_user_id: Union[int, float] = raw_data.overridden_by_user_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.AiModelDecisions)
    query = query.filter(and_(models.AiModelDecisions.id == id))
    ai_model_decisions_edited_record = query.first()

    if ai_model_decisions_edited_record:
        for key, value in {
            "id": id,
            "entity_id": entity_id,
            "ai_model_id": ai_model_id,
            "entity_type": entity_type,
            "created_at_dt": created_at_dt,
            "output_result": output_result,
            "input_features": input_features,
            "was_overridden": was_overridden,
            "override_reason": override_reason,
            "confidence_score": confidence_score,
            "overridden_by_user_id": overridden_by_user_id,
        }.items():
            setattr(ai_model_decisions_edited_record, key, value)

        db.commit()

        db.refresh(ai_model_decisions_edited_record)

        ai_model_decisions_edited_record = (
            ai_model_decisions_edited_record.to_dict()
            if hasattr(ai_model_decisions_edited_record, "to_dict")
            else vars(ai_model_decisions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_model_decisions_edited_record": ai_model_decisions_edited_record},
    }
    return res


async def delete_ai_model_decisions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.AiModelDecisions)
    query = query.filter(and_(models.AiModelDecisions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        ai_model_decisions_deleted = record_to_delete.to_dict()
    else:
        ai_model_decisions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_model_decisions_deleted": ai_model_decisions_deleted},
    }
    return res


async def get_lab_instruments(
    request: Request,
    db: Session,
):

    query = db.query(models.LabInstruments)

    lab_instruments_all = query.all()
    lab_instruments_all = (
        [new_data.to_dict() for new_data in lab_instruments_all]
        if lab_instruments_all
        else lab_instruments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lab_instruments_all": lab_instruments_all},
    }
    return res


async def get_lab_instruments_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.LabInstruments)
    query = query.filter(and_(models.LabInstruments.id == id))

    lab_instruments_one = query.first()

    lab_instruments_one = (
        (
            lab_instruments_one.to_dict()
            if hasattr(lab_instruments_one, "to_dict")
            else vars(lab_instruments_one)
        )
        if lab_instruments_one
        else lab_instruments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lab_instruments_one": lab_instruments_one},
    }
    return res


async def post_lab_instruments(
    request: Request,
    db: Session,
    raw_data: schemas.PostLabInstruments,
):
    facility_id: Union[int, float] = raw_data.facility_id
    instrument_name: str = raw_data.instrument_name
    instrument_type: str = raw_data.instrument_type
    serial_number: str = raw_data.serial_number
    integration_connection_id: Union[int, float] = raw_data.integration_connection_id
    status: str = raw_data.status
    last_heartbeat_dt: str = convert_to_datetime(raw_data.last_heartbeat_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "status": status,
        "facility_id": facility_id,
        "created_at_dt": created_at_dt,
        "serial_number": serial_number,
        "updated_at_dt": updated_at_dt,
        "instrument_name": instrument_name,
        "instrument_type": instrument_type,
        "last_heartbeat_dt": last_heartbeat_dt,
        "integration_connection_id": integration_connection_id,
    }
    new_lab_instruments = models.LabInstruments(**record_to_be_added)
    db.add(new_lab_instruments)
    db.commit()
    db.refresh(new_lab_instruments)
    lab_instruments_inserted_record = new_lab_instruments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lab_instruments_inserted_record": lab_instruments_inserted_record},
    }
    return res


async def delete_research_documents_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ResearchDocuments)
    query = query.filter(and_(models.ResearchDocuments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        research_documents_deleted = record_to_delete.to_dict()
    else:
        research_documents_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"research_documents_deleted": research_documents_deleted},
    }
    return res


async def put_lab_instruments_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutLabInstrumentsId,
):
    id: str = raw_data.id
    facility_id: Union[int, float] = raw_data.facility_id
    instrument_name: str = raw_data.instrument_name
    instrument_type: str = raw_data.instrument_type
    serial_number: str = raw_data.serial_number
    integration_connection_id: Union[int, float] = raw_data.integration_connection_id
    status: str = raw_data.status
    last_heartbeat_dt: str = convert_to_datetime(raw_data.last_heartbeat_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.LabInstruments)
    query = query.filter(and_(models.LabInstruments.id == id))
    lab_instruments_edited_record = query.first()

    if lab_instruments_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "facility_id": facility_id,
            "created_at_dt": created_at_dt,
            "serial_number": serial_number,
            "updated_at_dt": updated_at_dt,
            "instrument_name": instrument_name,
            "instrument_type": instrument_type,
            "last_heartbeat_dt": last_heartbeat_dt,
            "integration_connection_id": integration_connection_id,
        }.items():
            setattr(lab_instruments_edited_record, key, value)

        db.commit()

        db.refresh(lab_instruments_edited_record)

        lab_instruments_edited_record = (
            lab_instruments_edited_record.to_dict()
            if hasattr(lab_instruments_edited_record, "to_dict")
            else vars(lab_instruments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lab_instruments_edited_record": lab_instruments_edited_record},
    }
    return res


async def delete_lab_instruments_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.LabInstruments)
    query = query.filter(and_(models.LabInstruments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        lab_instruments_deleted = record_to_delete.to_dict()
    else:
        lab_instruments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lab_instruments_deleted": lab_instruments_deleted},
    }
    return res


async def get_alert_notification_recipients(
    request: Request,
    db: Session,
):

    query = db.query(models.AlertNotificationRecipients)

    alert_notification_recipients_all = query.all()
    alert_notification_recipients_all = (
        [new_data.to_dict() for new_data in alert_notification_recipients_all]
        if alert_notification_recipients_all
        else alert_notification_recipients_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "alert_notification_recipients_all": alert_notification_recipients_all
        },
    }
    return res


async def get_audit_logs(
    request: Request,
    db: Session,
):

    query = db.query(models.AuditLogs)

    audit_logs_all = query.all()
    audit_logs_all = (
        [new_data.to_dict() for new_data in audit_logs_all]
        if audit_logs_all
        else audit_logs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_logs_all": audit_logs_all},
    }
    return res


async def get_clinical_trials(
    request: Request,
    db: Session,
):

    query = db.query(models.ClinicalTrials)

    clinical_trials_all = query.all()
    clinical_trials_all = (
        [new_data.to_dict() for new_data in clinical_trials_all]
        if clinical_trials_all
        else clinical_trials_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clinical_trials_all": clinical_trials_all},
    }
    return res


async def get_outbreak_alert_units(
    request: Request,
    db: Session,
):

    query = db.query(models.OutbreakAlertUnits)

    outbreak_alert_units_all = query.all()
    outbreak_alert_units_all = (
        [new_data.to_dict() for new_data in outbreak_alert_units_all]
        if outbreak_alert_units_all
        else outbreak_alert_units_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"outbreak_alert_units_all": outbreak_alert_units_all},
    }
    return res


async def get_alert_notification_recipients_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.AlertNotificationRecipients)
    query = query.filter(and_(models.AlertNotificationRecipients.id == id))

    alert_notification_recipients_one = query.first()

    alert_notification_recipients_one = (
        (
            alert_notification_recipients_one.to_dict()
            if hasattr(alert_notification_recipients_one, "to_dict")
            else vars(alert_notification_recipients_one)
        )
        if alert_notification_recipients_one
        else alert_notification_recipients_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "alert_notification_recipients_one": alert_notification_recipients_one
        },
    }
    return res


async def get_audit_logs_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.AuditLogs)
    query = query.filter(and_(models.AuditLogs.id == id))

    audit_logs_one = query.first()

    audit_logs_one = (
        (
            audit_logs_one.to_dict()
            if hasattr(audit_logs_one, "to_dict")
            else vars(audit_logs_one)
        )
        if audit_logs_one
        else audit_logs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_logs_one": audit_logs_one},
    }
    return res


async def post_audit_logs(
    request: Request,
    db: Session,
    raw_data: schemas.PostAuditLogs,
):
    user_id: Union[int, float] = raw_data.user_id
    action_type: str = raw_data.action_type
    entity_type: str = raw_data.entity_type
    entity_id: Union[int, float] = raw_data.entity_id
    previous_value: str = raw_data.previous_value
    new_value: str = raw_data.new_value
    ip_address: str = raw_data.ip_address
    user_agent: str = raw_data.user_agent
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "entity_id": entity_id,
        "new_value": new_value,
        "ip_address": ip_address,
        "user_agent": user_agent,
        "action_type": action_type,
        "entity_type": entity_type,
        "created_at_dt": created_at_dt,
        "previous_value": previous_value,
    }
    new_audit_logs = models.AuditLogs(**record_to_be_added)
    db.add(new_audit_logs)
    db.commit()
    db.refresh(new_audit_logs)
    audit_logs_inserted_record = new_audit_logs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_logs_inserted_record": audit_logs_inserted_record},
    }
    return res


async def put_audit_logs_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAuditLogsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    action_type: str = raw_data.action_type
    entity_type: str = raw_data.entity_type
    entity_id: Union[int, float] = raw_data.entity_id
    previous_value: str = raw_data.previous_value
    new_value: str = raw_data.new_value
    ip_address: str = raw_data.ip_address
    user_agent: str = raw_data.user_agent
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.AuditLogs)
    query = query.filter(and_(models.AuditLogs.id == id))
    audit_logs_edited_record = query.first()

    if audit_logs_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "entity_id": entity_id,
            "new_value": new_value,
            "ip_address": ip_address,
            "user_agent": user_agent,
            "action_type": action_type,
            "entity_type": entity_type,
            "created_at_dt": created_at_dt,
            "previous_value": previous_value,
        }.items():
            setattr(audit_logs_edited_record, key, value)

        db.commit()

        db.refresh(audit_logs_edited_record)

        audit_logs_edited_record = (
            audit_logs_edited_record.to_dict()
            if hasattr(audit_logs_edited_record, "to_dict")
            else vars(audit_logs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_logs_edited_record": audit_logs_edited_record},
    }
    return res


async def get_clinical_trials_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ClinicalTrials)
    query = query.filter(and_(models.ClinicalTrials.id == id))

    clinical_trials_one = query.first()

    clinical_trials_one = (
        (
            clinical_trials_one.to_dict()
            if hasattr(clinical_trials_one, "to_dict")
            else vars(clinical_trials_one)
        )
        if clinical_trials_one
        else clinical_trials_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clinical_trials_one": clinical_trials_one},
    }
    return res


async def post_clinical_trials(
    request: Request,
    db: Session,
    raw_data: schemas.PostClinicalTrials,
):
    protocol_number: str = raw_data.protocol_number
    title: str = raw_data.title
    sponsor: str = raw_data.sponsor
    phase: str = raw_data.phase
    therapeutic_area: str = raw_data.therapeutic_area
    inclusion_criteria: str = raw_data.inclusion_criteria
    exclusion_criteria: str = raw_data.exclusion_criteria
    enrollment_target: Union[int, float] = raw_data.enrollment_target
    enrolled_count: Union[int, float] = raw_data.enrolled_count
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "phase": phase,
        "title": title,
        "status": status,
        "sponsor": sponsor,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
        "enrolled_count": enrolled_count,
        "protocol_number": protocol_number,
        "therapeutic_area": therapeutic_area,
        "enrollment_target": enrollment_target,
        "exclusion_criteria": exclusion_criteria,
        "inclusion_criteria": inclusion_criteria,
    }
    new_clinical_trials = models.ClinicalTrials(**record_to_be_added)
    db.add(new_clinical_trials)
    db.commit()
    db.refresh(new_clinical_trials)
    clinical_trials_inserted_record = new_clinical_trials.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clinical_trials_inserted_record": clinical_trials_inserted_record},
    }
    return res


async def get_outbreak_alert_units_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.OutbreakAlertUnits)
    query = query.filter(and_(models.OutbreakAlertUnits.id == id))

    outbreak_alert_units_one = query.first()

    outbreak_alert_units_one = (
        (
            outbreak_alert_units_one.to_dict()
            if hasattr(outbreak_alert_units_one, "to_dict")
            else vars(outbreak_alert_units_one)
        )
        if outbreak_alert_units_one
        else outbreak_alert_units_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"outbreak_alert_units_one": outbreak_alert_units_one},
    }
    return res


async def post_outbreak_alert_units(
    request: Request,
    db: Session,
    raw_data: schemas.PostOutbreakAlertUnits,
):
    outbreak_alert_id: Union[int, float] = raw_data.outbreak_alert_id
    facility_id: Union[int, float] = raw_data.facility_id
    unit_name: str = raw_data.unit_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "unit_name": unit_name,
        "facility_id": facility_id,
        "created_at_dt": created_at_dt,
        "outbreak_alert_id": outbreak_alert_id,
    }
    new_outbreak_alert_units = models.OutbreakAlertUnits(**record_to_be_added)
    db.add(new_outbreak_alert_units)
    db.commit()
    db.refresh(new_outbreak_alert_units)
    outbreak_alert_units_inserted_record = new_outbreak_alert_units.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "outbreak_alert_units_inserted_record": outbreak_alert_units_inserted_record
        },
    }
    return res


async def post_alert_notification_recipients(
    request: Request,
    db: Session,
    raw_data: schemas.PostAlertNotificationRecipients,
):
    alert_notification_id: Union[int, float] = raw_data.alert_notification_id
    user_id: Union[int, float] = raw_data.user_id
    is_acknowledged: Union[int, float] = raw_data.is_acknowledged
    acknowledged_at_dt: str = convert_to_datetime(raw_data.acknowledged_at_dt)
    escalated_to_user_id: Union[int, float] = raw_data.escalated_to_user_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "created_at_dt": created_at_dt,
        "is_acknowledged": is_acknowledged,
        "acknowledged_at_dt": acknowledged_at_dt,
        "escalated_to_user_id": escalated_to_user_id,
        "alert_notification_id": alert_notification_id,
    }
    new_alert_notification_recipients = models.AlertNotificationRecipients(
        **record_to_be_added
    )
    db.add(new_alert_notification_recipients)
    db.commit()
    db.refresh(new_alert_notification_recipients)
    alert_notification_recipients_inserted_record = (
        new_alert_notification_recipients.to_dict()
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "alert_notification_recipients_inserted_record": alert_notification_recipients_inserted_record
        },
    }
    return res


async def put_alert_notification_recipients_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAlertNotificationRecipientsId,
):
    id: str = raw_data.id
    alert_notification_id: Union[int, float] = raw_data.alert_notification_id
    user_id: Union[int, float] = raw_data.user_id
    is_acknowledged: Union[int, float] = raw_data.is_acknowledged
    acknowledged_at_dt: str = convert_to_datetime(raw_data.acknowledged_at_dt)
    escalated_to_user_id: Union[int, float] = raw_data.escalated_to_user_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.AlertNotificationRecipients)
    query = query.filter(and_(models.AlertNotificationRecipients.id == id))
    alert_notification_recipients_edited_record = query.first()

    if alert_notification_recipients_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
            "is_acknowledged": is_acknowledged,
            "acknowledged_at_dt": acknowledged_at_dt,
            "escalated_to_user_id": escalated_to_user_id,
            "alert_notification_id": alert_notification_id,
        }.items():
            setattr(alert_notification_recipients_edited_record, key, value)

        db.commit()

        db.refresh(alert_notification_recipients_edited_record)

        alert_notification_recipients_edited_record = (
            alert_notification_recipients_edited_record.to_dict()
            if hasattr(alert_notification_recipients_edited_record, "to_dict")
            else vars(alert_notification_recipients_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "alert_notification_recipients_edited_record": alert_notification_recipients_edited_record
        },
    }
    return res


async def delete_alert_notification_recipients_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.AlertNotificationRecipients)
    query = query.filter(and_(models.AlertNotificationRecipients.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        alert_notification_recipients_deleted = record_to_delete.to_dict()
    else:
        alert_notification_recipients_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "alert_notification_recipients_deleted": alert_notification_recipients_deleted
        },
    }
    return res


async def get_trial_sites(
    request: Request,
    db: Session,
):

    query = db.query(models.TrialSites)

    trial_sites_all = query.all()
    trial_sites_all = (
        [new_data.to_dict() for new_data in trial_sites_all]
        if trial_sites_all
        else trial_sites_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trial_sites_all": trial_sites_all},
    }
    return res


async def put_outbreak_alert_units_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutOutbreakAlertUnitsId,
):
    id: str = raw_data.id
    outbreak_alert_id: Union[int, float] = raw_data.outbreak_alert_id
    facility_id: Union[int, float] = raw_data.facility_id
    unit_name: str = raw_data.unit_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.OutbreakAlertUnits)
    query = query.filter(and_(models.OutbreakAlertUnits.id == id))
    outbreak_alert_units_edited_record = query.first()

    if outbreak_alert_units_edited_record:
        for key, value in {
            "id": id,
            "unit_name": unit_name,
            "facility_id": facility_id,
            "created_at_dt": created_at_dt,
            "outbreak_alert_id": outbreak_alert_id,
        }.items():
            setattr(outbreak_alert_units_edited_record, key, value)

        db.commit()

        db.refresh(outbreak_alert_units_edited_record)

        outbreak_alert_units_edited_record = (
            outbreak_alert_units_edited_record.to_dict()
            if hasattr(outbreak_alert_units_edited_record, "to_dict")
            else vars(outbreak_alert_units_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "outbreak_alert_units_edited_record": outbreak_alert_units_edited_record
        },
    }
    return res


async def delete_outbreak_alert_units_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.OutbreakAlertUnits)
    query = query.filter(and_(models.OutbreakAlertUnits.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        outbreak_alert_units_deleted = record_to_delete.to_dict()
    else:
        outbreak_alert_units_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"outbreak_alert_units_deleted": outbreak_alert_units_deleted},
    }
    return res


async def delete_audit_logs_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.AuditLogs)
    query = query.filter(and_(models.AuditLogs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        audit_logs_deleted = record_to_delete.to_dict()
    else:
        audit_logs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_logs_deleted": audit_logs_deleted},
    }
    return res


async def get_user_profiles(
    request: Request,
    db: Session,
):

    query = db.query(models.UserProfiles)

    user_profiles_all = query.all()
    user_profiles_all = (
        [new_data.to_dict() for new_data in user_profiles_all]
        if user_profiles_all
        else user_profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_profiles_all": user_profiles_all},
    }
    return res


async def put_clinical_trials_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutClinicalTrialsId,
):
    id: str = raw_data.id
    protocol_number: str = raw_data.protocol_number
    title: str = raw_data.title
    sponsor: str = raw_data.sponsor
    phase: str = raw_data.phase
    therapeutic_area: str = raw_data.therapeutic_area
    inclusion_criteria: str = raw_data.inclusion_criteria
    exclusion_criteria: str = raw_data.exclusion_criteria
    enrollment_target: Union[int, float] = raw_data.enrollment_target
    enrolled_count: Union[int, float] = raw_data.enrolled_count
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.ClinicalTrials)
    query = query.filter(and_(models.ClinicalTrials.id == id))
    clinical_trials_edited_record = query.first()

    if clinical_trials_edited_record:
        for key, value in {
            "id": id,
            "phase": phase,
            "title": title,
            "status": status,
            "sponsor": sponsor,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
            "enrolled_count": enrolled_count,
            "protocol_number": protocol_number,
            "therapeutic_area": therapeutic_area,
            "enrollment_target": enrollment_target,
            "exclusion_criteria": exclusion_criteria,
            "inclusion_criteria": inclusion_criteria,
        }.items():
            setattr(clinical_trials_edited_record, key, value)

        db.commit()

        db.refresh(clinical_trials_edited_record)

        clinical_trials_edited_record = (
            clinical_trials_edited_record.to_dict()
            if hasattr(clinical_trials_edited_record, "to_dict")
            else vars(clinical_trials_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clinical_trials_edited_record": clinical_trials_edited_record},
    }
    return res


async def delete_clinical_trials_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ClinicalTrials)
    query = query.filter(and_(models.ClinicalTrials.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        clinical_trials_deleted = record_to_delete.to_dict()
    else:
        clinical_trials_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clinical_trials_deleted": clinical_trials_deleted},
    }
    return res


async def get_trial_sites_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.TrialSites)
    query = query.filter(and_(models.TrialSites.id == id))

    trial_sites_one = query.first()

    trial_sites_one = (
        (
            trial_sites_one.to_dict()
            if hasattr(trial_sites_one, "to_dict")
            else vars(trial_sites_one)
        )
        if trial_sites_one
        else trial_sites_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trial_sites_one": trial_sites_one},
    }
    return res


async def post_trial_sites(
    request: Request,
    db: Session,
    raw_data: schemas.PostTrialSites,
):
    trial_id: Union[int, float] = raw_data.trial_id
    facility_id: Union[int, float] = raw_data.facility_id
    site_status: str = raw_data.site_status
    activation_dt: str = convert_to_datetime(raw_data.activation_dt)
    principal_investigator_id: Union[int, float] = raw_data.principal_investigator_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "trial_id": trial_id,
        "facility_id": facility_id,
        "site_status": site_status,
        "activation_dt": activation_dt,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
        "principal_investigator_id": principal_investigator_id,
    }
    new_trial_sites = models.TrialSites(**record_to_be_added)
    db.add(new_trial_sites)
    db.commit()
    db.refresh(new_trial_sites)
    trial_sites_inserted_record = new_trial_sites.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trial_sites_inserted_record": trial_sites_inserted_record},
    }
    return res


async def get_user_profiles_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.UserProfiles)
    query = query.filter(and_(models.UserProfiles.id == id))

    user_profiles_one = query.first()

    user_profiles_one = (
        (
            user_profiles_one.to_dict()
            if hasattr(user_profiles_one, "to_dict")
            else vars(user_profiles_one)
        )
        if user_profiles_one
        else user_profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_profiles_one": user_profiles_one},
    }
    return res


async def put_trial_sites_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTrialSitesId,
):
    id: str = raw_data.id
    trial_id: Union[int, float] = raw_data.trial_id
    facility_id: Union[int, float] = raw_data.facility_id
    site_status: str = raw_data.site_status
    activation_dt: str = convert_to_datetime(raw_data.activation_dt)
    principal_investigator_id: Union[int, float] = raw_data.principal_investigator_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.TrialSites)
    query = query.filter(and_(models.TrialSites.id == id))
    trial_sites_edited_record = query.first()

    if trial_sites_edited_record:
        for key, value in {
            "id": id,
            "trial_id": trial_id,
            "facility_id": facility_id,
            "site_status": site_status,
            "activation_dt": activation_dt,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
            "principal_investigator_id": principal_investigator_id,
        }.items():
            setattr(trial_sites_edited_record, key, value)

        db.commit()

        db.refresh(trial_sites_edited_record)

        trial_sites_edited_record = (
            trial_sites_edited_record.to_dict()
            if hasattr(trial_sites_edited_record, "to_dict")
            else vars(trial_sites_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trial_sites_edited_record": trial_sites_edited_record},
    }
    return res


async def delete_trial_sites_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.TrialSites)
    query = query.filter(and_(models.TrialSites.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        trial_sites_deleted = record_to_delete.to_dict()
    else:
        trial_sites_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trial_sites_deleted": trial_sites_deleted},
    }
    return res


async def post_user_profiles(
    request: Request,
    db: Session,
    raw_data: schemas.PostUserProfiles,
):
    user_id: Union[int, float] = raw_data.user_id
    full_name: str = raw_data.full_name
    role: str = raw_data.role
    facility_id: Union[int, float] = raw_data.facility_id
    notification_preferences: str = raw_data.notification_preferences
    last_login_dt: str = convert_to_datetime(raw_data.last_login_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "role": role,
        "user_id": user_id,
        "full_name": full_name,
        "facility_id": facility_id,
        "last_login_dt": last_login_dt,
        "updated_at_dt": updated_at_dt,
        "notification_preferences": notification_preferences,
    }
    new_user_profiles = models.UserProfiles(**record_to_be_added)
    db.add(new_user_profiles)
    db.commit()
    db.refresh(new_user_profiles)
    user_profiles_inserted_record = new_user_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_profiles_inserted_record": user_profiles_inserted_record},
    }
    return res


async def get_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_user_profiles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUserProfilesId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    full_name: str = raw_data.full_name
    role: str = raw_data.role
    facility_id: Union[int, float] = raw_data.facility_id
    notification_preferences: str = raw_data.notification_preferences
    last_login_dt: str = convert_to_datetime(raw_data.last_login_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.UserProfiles)
    query = query.filter(and_(models.UserProfiles.id == id))
    user_profiles_edited_record = query.first()

    if user_profiles_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "user_id": user_id,
            "full_name": full_name,
            "facility_id": facility_id,
            "last_login_dt": last_login_dt,
            "updated_at_dt": updated_at_dt,
            "notification_preferences": notification_preferences,
        }.items():
            setattr(user_profiles_edited_record, key, value)

        db.commit()

        db.refresh(user_profiles_edited_record)

        user_profiles_edited_record = (
            user_profiles_edited_record.to_dict()
            if hasattr(user_profiles_edited_record, "to_dict")
            else vars(user_profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_profiles_edited_record": user_profiles_edited_record},
    }
    return res


async def delete_user_profiles_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.UserProfiles)
    query = query.filter(and_(models.UserProfiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_profiles_deleted = record_to_delete.to_dict()
    else:
        user_profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_profiles_deleted": user_profiles_deleted},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: str = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res
