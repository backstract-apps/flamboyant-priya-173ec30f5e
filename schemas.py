from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class AdverseEvents(BaseModel):
    trial_id: int
    patient_id: int
    reported_by_user_id: Optional[Union[int, float]]=None
    event_description: str
    severity: str
    is_serious: Optional[Union[int, float]]=None
    is_related_to_treatment: Optional[Union[int, float]]=None
    onset_dt: Optional[Any]=None
    resolution_dt: Optional[Any]=None
    status: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadAdverseEvents(BaseModel):
    trial_id: int
    patient_id: int
    reported_by_user_id: Optional[Union[int, float]]=None
    event_description: str
    severity: str
    is_serious: Optional[Union[int, float]]=None
    is_related_to_treatment: Optional[Union[int, float]]=None
    onset_dt: Optional[Any]=None
    resolution_dt: Optional[Any]=None
    status: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class AiModelDecisions(BaseModel):
    ai_model_id: int
    entity_type: str
    entity_id: int
    confidence_score: Optional[float]=None
    input_features: Optional[str]=None
    output_result: Optional[str]=None
    was_overridden: Optional[Union[int, float]]=None
    override_reason: Optional[str]=None
    overridden_by_user_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadAiModelDecisions(BaseModel):
    ai_model_id: int
    entity_type: str
    entity_id: int
    confidence_score: Optional[float]=None
    input_features: Optional[str]=None
    output_result: Optional[str]=None
    was_overridden: Optional[Union[int, float]]=None
    override_reason: Optional[str]=None
    overridden_by_user_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class AiModelMetrics(BaseModel):
    ai_model_id: int
    metric_name: str
    metric_value: float
    evaluation_period_start_dt: Optional[Any]=None
    evaluation_period_end_dt: Optional[Any]=None
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadAiModelMetrics(BaseModel):
    ai_model_id: int
    metric_name: str
    metric_value: float
    evaluation_period_start_dt: Optional[Any]=None
    evaluation_period_end_dt: Optional[Any]=None
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class AiModels(BaseModel):
    model_name: str
    model_version: str
    module: str
    description: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    deployed_at_dt: Optional[Any]=None
    deprecated_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadAiModels(BaseModel):
    model_name: str
    model_version: str
    module: str
    description: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    deployed_at_dt: Optional[Any]=None
    deprecated_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class AlertNotificationRecipients(BaseModel):
    alert_notification_id: int
    user_id: int
    is_acknowledged: Optional[Union[int, float]]=None
    acknowledged_at_dt: Optional[Any]=None
    escalated_to_user_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadAlertNotificationRecipients(BaseModel):
    alert_notification_id: int
    user_id: int
    is_acknowledged: Optional[Union[int, float]]=None
    acknowledged_at_dt: Optional[Any]=None
    escalated_to_user_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class AlertNotifications(BaseModel):
    alert_type: str
    severity: str
    title: str
    message: str
    source_entity_type: Optional[str]=None
    source_entity_id: Optional[Union[int, float]]=None
    is_broadcast: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadAlertNotifications(BaseModel):
    alert_type: str
    severity: str
    title: str
    message: str
    source_entity_type: Optional[str]=None
    source_entity_id: Optional[Union[int, float]]=None
    is_broadcast: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class AmrTrendSnapshots(BaseModel):
    facility_id: int
    unit_name: Optional[str]=None
    organism: str
    antibiotic: str
    resistance_rate: float
    total_isolates: int
    resistant_isolates: int
    snapshot_period_start_dt: Any
    snapshot_period_end_dt: Any
    created_at_dt: Optional[Any]=None


class ReadAmrTrendSnapshots(BaseModel):
    facility_id: int
    unit_name: Optional[str]=None
    organism: str
    antibiotic: str
    resistance_rate: float
    total_isolates: int
    resistant_isolates: int
    snapshot_period_start_dt: Any
    snapshot_period_end_dt: Any
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class AuditLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    action_type: str
    entity_type: str
    entity_id: Optional[Union[int, float]]=None
    previous_value: Optional[str]=None
    new_value: Optional[str]=None
    ip_address: Optional[str]=None
    user_agent: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadAuditLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    action_type: str
    entity_type: str
    entity_id: Optional[Union[int, float]]=None
    previous_value: Optional[str]=None
    new_value: Optional[str]=None
    ip_address: Optional[str]=None
    user_agent: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ClinicalTrials(BaseModel):
    protocol_number: str
    title: str
    sponsor: Optional[str]=None
    phase: Optional[str]=None
    therapeutic_area: Optional[str]=None
    inclusion_criteria: Optional[str]=None
    exclusion_criteria: Optional[str]=None
    enrollment_target: Optional[Union[int, float]]=None
    enrolled_count: Optional[Union[int, float]]=None
    status: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadClinicalTrials(BaseModel):
    protocol_number: str
    title: str
    sponsor: Optional[str]=None
    phase: Optional[str]=None
    therapeutic_area: Optional[str]=None
    inclusion_criteria: Optional[str]=None
    exclusion_criteria: Optional[str]=None
    enrollment_target: Optional[Union[int, float]]=None
    enrolled_count: Optional[Union[int, float]]=None
    status: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Facilities(BaseModel):
    name: str
    facility_type: Optional[str]=None
    address_line1: Optional[str]=None
    address_line2: Optional[str]=None
    city: Optional[str]=None
    state_province: Optional[str]=None
    postal_code: Optional[str]=None
    country: Optional[str]=None
    contact_email: Optional[str]=None
    contact_phone: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadFacilities(BaseModel):
    name: str
    facility_type: Optional[str]=None
    address_line1: Optional[str]=None
    address_line2: Optional[str]=None
    city: Optional[str]=None
    state_province: Optional[str]=None
    postal_code: Optional[str]=None
    country: Optional[str]=None
    contact_email: Optional[str]=None
    contact_phone: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class IntegrationConnections(BaseModel):
    facility_id: int
    integration_type: str
    system_name: str
    endpoint_url: Optional[str]=None
    auth_method: Optional[str]=None
    connection_status: str
    last_sync_dt: Optional[Any]=None
    config_json: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadIntegrationConnections(BaseModel):
    facility_id: int
    integration_type: str
    system_name: str
    endpoint_url: Optional[str]=None
    auth_method: Optional[str]=None
    connection_status: str
    last_sync_dt: Optional[Any]=None
    config_json: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class KpiSnapshots(BaseModel):
    facility_id: int
    kpi_category: str
    kpi_name: str
    kpi_value: float
    unit_of_measure: Optional[str]=None
    snapshot_period_start_dt: Any
    snapshot_period_end_dt: Any
    created_at_dt: Optional[Any]=None


class ReadKpiSnapshots(BaseModel):
    facility_id: int
    kpi_category: str
    kpi_name: str
    kpi_value: float
    unit_of_measure: Optional[str]=None
    snapshot_period_start_dt: Any
    snapshot_period_end_dt: Any
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class LabInstruments(BaseModel):
    facility_id: int
    instrument_name: str
    instrument_type: Optional[str]=None
    serial_number: Optional[str]=None
    integration_connection_id: Optional[Union[int, float]]=None
    status: str
    last_heartbeat_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadLabInstruments(BaseModel):
    facility_id: int
    instrument_name: str
    instrument_type: Optional[str]=None
    serial_number: Optional[str]=None
    integration_connection_id: Optional[Union[int, float]]=None
    status: str
    last_heartbeat_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class LabSpecimens(BaseModel):
    patient_id: int
    accession_number: str
    specimen_type: str
    collection_dt: Any
    organism_identified: Optional[str]=None
    ai_identification_confidence: Optional[float]=None
    antibiogram: Optional[str]=None
    result_status: str
    signed_out_by: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadLabSpecimens(BaseModel):
    patient_id: int
    accession_number: str
    specimen_type: str
    collection_dt: Any
    organism_identified: Optional[str]=None
    ai_identification_confidence: Optional[float]=None
    antibiogram: Optional[str]=None
    result_status: str
    signed_out_by: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class OutbreakAlertSpecimens(BaseModel):
    outbreak_alert_id: int
    specimen_id: int
    linked_at_dt: Optional[Any]=None


class ReadOutbreakAlertSpecimens(BaseModel):
    outbreak_alert_id: int
    specimen_id: int
    linked_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class OutbreakAlertUnits(BaseModel):
    outbreak_alert_id: int
    facility_id: int
    unit_name: str
    created_at_dt: Optional[Any]=None


class ReadOutbreakAlertUnits(BaseModel):
    outbreak_alert_id: int
    facility_id: int
    unit_name: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class OutbreakAlerts(BaseModel):
    pathogen: str
    organism_type: Optional[str]=None
    case_count: int
    genomic_cluster_id: Optional[str]=None
    severity: str
    detection_method: str
    status: str
    recommended_protocol: Optional[str]=None
    created_at_dt: Optional[Any]=None
    resolved_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadOutbreakAlerts(BaseModel):
    pathogen: str
    organism_type: Optional[str]=None
    case_count: int
    genomic_cluster_id: Optional[str]=None
    severity: str
    detection_method: str
    status: str
    recommended_protocol: Optional[str]=None
    created_at_dt: Optional[Any]=None
    resolved_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Patients(BaseModel):
    mrn: str
    full_name: str
    date_of_birth: Optional[str]=None
    sex: Optional[str]=None
    ethnicity: Optional[str]=None
    diagnosis_codes: Optional[str]=None
    current_medications: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadPatients(BaseModel):
    mrn: str
    full_name: str
    date_of_birth: Optional[str]=None
    sex: Optional[str]=None
    ethnicity: Optional[str]=None
    diagnosis_codes: Optional[str]=None
    current_medications: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ResearchDocuments(BaseModel):
    trial_id: int
    document_type: str
    title: str
    version: Optional[str]=None
    file_path: Optional[str]=None
    uploaded_by_user_id: Optional[Union[int, float]]=None
    status: str
    approved_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadResearchDocuments(BaseModel):
    trial_id: int
    document_type: str
    title: str
    version: Optional[str]=None
    file_path: Optional[str]=None
    uploaded_by_user_id: Optional[Union[int, float]]=None
    status: str
    approved_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class TrialMatches(BaseModel):
    patient_id: int
    trial_id: int
    eligibility_score: Optional[float]=None
    criterion_breakdown: Optional[str]=None
    match_status: str
    assigned_coordinator_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadTrialMatches(BaseModel):
    patient_id: int
    trial_id: int
    eligibility_score: Optional[float]=None
    criterion_breakdown: Optional[str]=None
    match_status: str
    assigned_coordinator_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class TrialSites(BaseModel):
    trial_id: int
    facility_id: int
    site_status: str
    activation_dt: Optional[Any]=None
    principal_investigator_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadTrialSites(BaseModel):
    trial_id: int
    facility_id: int
    site_status: str
    activation_dt: Optional[Any]=None
    principal_investigator_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserProfiles(BaseModel):
    user_id: int
    full_name: str
    role: str
    facility_id: Optional[Union[int, float]]=None
    notification_preferences: Optional[str]=None
    last_login_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadUserProfiles(BaseModel):
    user_id: int
    full_name: str
    role: str
    facility_id: Optional[Union[int, float]]=None
    notification_preferences: Optional[str]=None
    last_login_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostAmrTrendSnapshots(BaseModel):
    facility_id: Union[int, float] = Field(...)
    unit_name: Optional[str]=None
    organism: str = Field(..., max_length=255)
    antibiotic: str = Field(..., max_length=150)
    resistance_rate: Any = Field(...)
    total_isolates: Union[int, float] = Field(...)
    resistant_isolates: Union[int, float] = Field(...)
    snapshot_period_start_dt: str = Field(..., max_length=100)
    snapshot_period_end_dt: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAmrTrendSnapshotsId(BaseModel):
    id: str = Field(..., max_length=100)
    facility_id: Union[int, float] = Field(...)
    unit_name: Optional[str]=None
    organism: str = Field(..., max_length=255)
    antibiotic: str = Field(..., max_length=150)
    resistance_rate: Any = Field(...)
    total_isolates: Union[int, float] = Field(...)
    resistant_isolates: Union[int, float] = Field(...)
    snapshot_period_start_dt: str = Field(..., max_length=100)
    snapshot_period_end_dt: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPatients(BaseModel):
    mrn: str = Field(..., max_length=50)
    full_name: str = Field(..., max_length=150)
    date_of_birth: Optional[str]=None
    sex: Optional[str]=None
    ethnicity: Optional[str]=None
    diagnosis_codes: Optional[str]=None
    current_medications: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPatientsId(BaseModel):
    id: str = Field(..., max_length=100)
    mrn: str = Field(..., max_length=50)
    full_name: str = Field(..., max_length=150)
    date_of_birth: Optional[str]=None
    sex: Optional[str]=None
    ethnicity: Optional[str]=None
    diagnosis_codes: Optional[str]=None
    current_medications: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostIntegrationConnections(BaseModel):
    facility_id: Union[int, float] = Field(...)
    integration_type: str = Field(..., max_length=50)
    system_name: str = Field(..., max_length=150)
    endpoint_url: Optional[str]=None
    auth_method: Optional[str]=None
    connection_status: str = Field(..., max_length=30)
    last_sync_dt: Optional[str]=None
    config_json: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutIntegrationConnectionsId(BaseModel):
    id: str = Field(..., max_length=100)
    facility_id: Union[int, float] = Field(...)
    integration_type: str = Field(..., max_length=50)
    system_name: str = Field(..., max_length=150)
    endpoint_url: Optional[str]=None
    auth_method: Optional[str]=None
    connection_status: str = Field(..., max_length=30)
    last_sync_dt: Optional[str]=None
    config_json: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAiModels(BaseModel):
    model_name: str = Field(..., max_length=150)
    model_version: str = Field(..., max_length=50)
    module: str = Field(..., max_length=50)
    description: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    deployed_at_dt: Optional[str]=None
    deprecated_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAiModelsId(BaseModel):
    id: str = Field(..., max_length=100)
    model_name: str = Field(..., max_length=150)
    model_version: str = Field(..., max_length=50)
    module: str = Field(..., max_length=50)
    description: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    deployed_at_dt: Optional[str]=None
    deprecated_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAlertNotifications(BaseModel):
    alert_type: str = Field(..., max_length=50)
    severity: str = Field(..., max_length=20)
    title: str = Field(..., max_length=255)
    message: str = Field(..., max_length=100)
    source_entity_type: Optional[str]=None
    source_entity_id: Optional[Union[int, float]]=None
    is_broadcast: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAlertNotificationsId(BaseModel):
    id: str = Field(..., max_length=100)
    alert_type: str = Field(..., max_length=50)
    severity: str = Field(..., max_length=20)
    title: str = Field(..., max_length=255)
    message: str = Field(..., max_length=100)
    source_entity_type: Optional[str]=None
    source_entity_id: Optional[Union[int, float]]=None
    is_broadcast: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOutbreakAlerts(BaseModel):
    pathogen: str = Field(..., max_length=255)
    organism_type: Optional[str]=None
    case_count: Union[int, float] = Field(...)
    genomic_cluster_id: Optional[str]=None
    severity: str = Field(..., max_length=20)
    detection_method: str = Field(..., max_length=20)
    status: str = Field(..., max_length=20)
    recommended_protocol: Optional[str]=None
    created_at_dt: Optional[str]=None
    resolved_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOutbreakAlertsId(BaseModel):
    id: str = Field(..., max_length=100)
    pathogen: str = Field(..., max_length=255)
    organism_type: Optional[str]=None
    case_count: Union[int, float] = Field(...)
    genomic_cluster_id: Optional[str]=None
    severity: str = Field(..., max_length=20)
    detection_method: str = Field(..., max_length=20)
    status: str = Field(..., max_length=20)
    recommended_protocol: Optional[str]=None
    created_at_dt: Optional[str]=None
    resolved_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostKpiSnapshots(BaseModel):
    facility_id: Union[int, float] = Field(...)
    kpi_category: str = Field(..., max_length=80)
    kpi_name: str = Field(..., max_length=150)
    kpi_value: Any = Field(...)
    unit_of_measure: Optional[str]=None
    snapshot_period_start_dt: str = Field(..., max_length=100)
    snapshot_period_end_dt: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutKpiSnapshotsId(BaseModel):
    id: str = Field(..., max_length=100)
    facility_id: Union[int, float] = Field(...)
    kpi_category: str = Field(..., max_length=80)
    kpi_name: str = Field(..., max_length=150)
    kpi_value: Any = Field(...)
    unit_of_measure: Optional[str]=None
    snapshot_period_start_dt: str = Field(..., max_length=100)
    snapshot_period_end_dt: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAdverseEvents(BaseModel):
    trial_id: Union[int, float] = Field(...)
    patient_id: Union[int, float] = Field(...)
    reported_by_user_id: Optional[Union[int, float]]=None
    event_description: str = Field(..., max_length=100)
    severity: str = Field(..., max_length=20)
    is_serious: Optional[Union[int, float]]=None
    is_related_to_treatment: Optional[Union[int, float]]=None
    onset_dt: Optional[str]=None
    resolution_dt: Optional[str]=None
    status: str = Field(..., max_length=30)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAdverseEventsId(BaseModel):
    id: str = Field(..., max_length=100)
    trial_id: Union[int, float] = Field(...)
    patient_id: Union[int, float] = Field(...)
    reported_by_user_id: Optional[Union[int, float]]=None
    event_description: str = Field(..., max_length=100)
    severity: str = Field(..., max_length=20)
    is_serious: Optional[Union[int, float]]=None
    is_related_to_treatment: Optional[Union[int, float]]=None
    onset_dt: Optional[str]=None
    resolution_dt: Optional[str]=None
    status: str = Field(..., max_length=30)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostFacilities(BaseModel):
    name: str = Field(..., max_length=255)
    facility_type: Optional[str]=None
    address_line1: Optional[str]=None
    address_line2: Optional[str]=None
    city: Optional[str]=None
    state_province: Optional[str]=None
    postal_code: Optional[str]=None
    country: Optional[str]=None
    contact_email: Optional[str]=None
    contact_phone: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAiModelMetrics(BaseModel):
    ai_model_id: Union[int, float] = Field(...)
    metric_name: str = Field(..., max_length=100)
    metric_value: Any = Field(...)
    evaluation_period_start_dt: Optional[str]=None
    evaluation_period_end_dt: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTrialMatches(BaseModel):
    patient_id: Union[int, float] = Field(...)
    trial_id: Union[int, float] = Field(...)
    eligibility_score: Optional[Any]=None
    criterion_breakdown: Optional[str]=None
    match_status: str = Field(..., max_length=30)
    assigned_coordinator_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTrialMatchesId(BaseModel):
    id: str = Field(..., max_length=100)
    patient_id: Union[int, float] = Field(...)
    trial_id: Union[int, float] = Field(...)
    eligibility_score: Optional[Any]=None
    criterion_breakdown: Optional[str]=None
    match_status: str = Field(..., max_length=30)
    assigned_coordinator_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutFacilitiesId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=255)
    facility_type: Optional[str]=None
    address_line1: Optional[str]=None
    address_line2: Optional[str]=None
    city: Optional[str]=None
    state_province: Optional[str]=None
    postal_code: Optional[str]=None
    country: Optional[str]=None
    contact_email: Optional[str]=None
    contact_phone: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAiModelMetricsId(BaseModel):
    id: str = Field(..., max_length=100)
    ai_model_id: Union[int, float] = Field(...)
    metric_name: str = Field(..., max_length=100)
    metric_value: Any = Field(...)
    evaluation_period_start_dt: Optional[str]=None
    evaluation_period_end_dt: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOutbreakAlertSpecimens(BaseModel):
    outbreak_alert_id: Union[int, float] = Field(...)
    specimen_id: Union[int, float] = Field(...)
    linked_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOutbreakAlertSpecimensId(BaseModel):
    id: str = Field(..., max_length=100)
    outbreak_alert_id: Union[int, float] = Field(...)
    specimen_id: Union[int, float] = Field(...)
    linked_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostResearchDocuments(BaseModel):
    trial_id: Union[int, float] = Field(...)
    document_type: str = Field(..., max_length=80)
    title: str = Field(..., max_length=255)
    version: Optional[str]=None
    file_path: Optional[str]=None
    uploaded_by_user_id: Optional[Union[int, float]]=None
    status: str = Field(..., max_length=30)
    approved_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutResearchDocumentsId(BaseModel):
    id: str = Field(..., max_length=100)
    trial_id: Union[int, float] = Field(...)
    document_type: str = Field(..., max_length=80)
    title: str = Field(..., max_length=255)
    version: Optional[str]=None
    file_path: Optional[str]=None
    uploaded_by_user_id: Optional[Union[int, float]]=None
    status: str = Field(..., max_length=30)
    approved_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAiModelDecisions(BaseModel):
    ai_model_id: Union[int, float] = Field(...)
    entity_type: str = Field(..., max_length=100)
    entity_id: Union[int, float] = Field(...)
    confidence_score: Optional[Any]=None
    input_features: Optional[str]=None
    output_result: Optional[str]=None
    was_overridden: Optional[Union[int, float]]=None
    override_reason: Optional[str]=None
    overridden_by_user_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLabSpecimens(BaseModel):
    patient_id: Union[int, float] = Field(...)
    accession_number: str = Field(..., max_length=100)
    specimen_type: str = Field(..., max_length=50)
    collection_dt: str = Field(..., max_length=100)
    organism_identified: Optional[str]=None
    ai_identification_confidence: Optional[Any]=None
    antibiogram: Optional[str]=None
    result_status: str = Field(..., max_length=20)
    signed_out_by: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLabSpecimensId(BaseModel):
    id: str = Field(..., max_length=100)
    patient_id: Union[int, float] = Field(...)
    accession_number: str = Field(..., max_length=100)
    specimen_type: str = Field(..., max_length=50)
    collection_dt: str = Field(..., max_length=100)
    organism_identified: Optional[str]=None
    ai_identification_confidence: Optional[Any]=None
    antibiogram: Optional[str]=None
    result_status: str = Field(..., max_length=20)
    signed_out_by: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAiModelDecisionsId(BaseModel):
    id: str = Field(..., max_length=100)
    ai_model_id: Union[int, float] = Field(...)
    entity_type: str = Field(..., max_length=100)
    entity_id: Union[int, float] = Field(...)
    confidence_score: Optional[Any]=None
    input_features: Optional[str]=None
    output_result: Optional[str]=None
    was_overridden: Optional[Union[int, float]]=None
    override_reason: Optional[str]=None
    overridden_by_user_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLabInstruments(BaseModel):
    facility_id: Union[int, float] = Field(...)
    instrument_name: str = Field(..., max_length=150)
    instrument_type: Optional[str]=None
    serial_number: Optional[str]=None
    integration_connection_id: Optional[Union[int, float]]=None
    status: str = Field(..., max_length=30)
    last_heartbeat_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLabInstrumentsId(BaseModel):
    id: str = Field(..., max_length=100)
    facility_id: Union[int, float] = Field(...)
    instrument_name: str = Field(..., max_length=150)
    instrument_type: Optional[str]=None
    serial_number: Optional[str]=None
    integration_connection_id: Optional[Union[int, float]]=None
    status: str = Field(..., max_length=30)
    last_heartbeat_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAuditLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    action_type: str = Field(..., max_length=100)
    entity_type: str = Field(..., max_length=100)
    entity_id: Optional[Union[int, float]]=None
    previous_value: Optional[str]=None
    new_value: Optional[str]=None
    ip_address: Optional[str]=None
    user_agent: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAuditLogsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    action_type: str = Field(..., max_length=100)
    entity_type: str = Field(..., max_length=100)
    entity_id: Optional[Union[int, float]]=None
    previous_value: Optional[str]=None
    new_value: Optional[str]=None
    ip_address: Optional[str]=None
    user_agent: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostClinicalTrials(BaseModel):
    protocol_number: str = Field(..., max_length=100)
    title: str = Field(..., max_length=255)
    sponsor: Optional[str]=None
    phase: Optional[str]=None
    therapeutic_area: Optional[str]=None
    inclusion_criteria: Optional[str]=None
    exclusion_criteria: Optional[str]=None
    enrollment_target: Optional[Union[int, float]]=None
    enrolled_count: Optional[Union[int, float]]=None
    status: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOutbreakAlertUnits(BaseModel):
    outbreak_alert_id: Union[int, float] = Field(...)
    facility_id: Union[int, float] = Field(...)
    unit_name: str = Field(..., max_length=150)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAlertNotificationRecipients(BaseModel):
    alert_notification_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    is_acknowledged: Optional[Union[int, float]]=None
    acknowledged_at_dt: Optional[str]=None
    escalated_to_user_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAlertNotificationRecipientsId(BaseModel):
    id: str = Field(..., max_length=100)
    alert_notification_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    is_acknowledged: Optional[Union[int, float]]=None
    acknowledged_at_dt: Optional[str]=None
    escalated_to_user_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOutbreakAlertUnitsId(BaseModel):
    id: str = Field(..., max_length=100)
    outbreak_alert_id: Union[int, float] = Field(...)
    facility_id: Union[int, float] = Field(...)
    unit_name: str = Field(..., max_length=150)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutClinicalTrialsId(BaseModel):
    id: str = Field(..., max_length=100)
    protocol_number: str = Field(..., max_length=100)
    title: str = Field(..., max_length=255)
    sponsor: Optional[str]=None
    phase: Optional[str]=None
    therapeutic_area: Optional[str]=None
    inclusion_criteria: Optional[str]=None
    exclusion_criteria: Optional[str]=None
    enrollment_target: Optional[Union[int, float]]=None
    enrolled_count: Optional[Union[int, float]]=None
    status: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTrialSites(BaseModel):
    trial_id: Union[int, float] = Field(...)
    facility_id: Union[int, float] = Field(...)
    site_status: str = Field(..., max_length=30)
    activation_dt: Optional[str]=None
    principal_investigator_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTrialSitesId(BaseModel):
    id: str = Field(..., max_length=100)
    trial_id: Union[int, float] = Field(...)
    facility_id: Union[int, float] = Field(...)
    site_status: str = Field(..., max_length=30)
    activation_dt: Optional[str]=None
    principal_investigator_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserProfiles(BaseModel):
    user_id: Union[int, float] = Field(...)
    full_name: str = Field(..., max_length=150)
    role: str = Field(..., max_length=50)
    facility_id: Optional[Union[int, float]]=None
    notification_preferences: Optional[str]=None
    last_login_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    full_name: str = Field(..., max_length=150)
    role: str = Field(..., max_length=50)
    facility_id: Optional[Union[int, float]]=None
    notification_preferences: Optional[str]=None
    last_login_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetLabSpecimensIdQueryParams(BaseModel):
    """Query parameter validation for get_lab_specimens_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAmrTrendSnapshotsIdQueryParams(BaseModel):
    """Query parameter validation for get_amr_trend_snapshots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAmrTrendSnapshotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_amr_trend_snapshots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPatientsIdQueryParams(BaseModel):
    """Query parameter validation for get_patients_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetIntegrationConnectionsIdQueryParams(BaseModel):
    """Query parameter validation for get_integration_connections_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAiModelsIdQueryParams(BaseModel):
    """Query parameter validation for get_ai_models_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteIntegrationConnectionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_integration_connections_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAlertNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for get_alert_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAiModelsIdQueryParams(BaseModel):
    """Query parameter validation for delete_ai_models_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAlertNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_alert_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePatientsIdQueryParams(BaseModel):
    """Query parameter validation for delete_patients_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOutbreakAlertsIdQueryParams(BaseModel):
    """Query parameter validation for get_outbreak_alerts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOutbreakAlertsIdQueryParams(BaseModel):
    """Query parameter validation for delete_outbreak_alerts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetKpiSnapshotsIdQueryParams(BaseModel):
    """Query parameter validation for get_kpi_snapshots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteKpiSnapshotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_kpi_snapshots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAdverseEventsIdQueryParams(BaseModel):
    """Query parameter validation for get_adverse_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAdverseEventsIdQueryParams(BaseModel):
    """Query parameter validation for delete_adverse_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFacilitiesIdQueryParams(BaseModel):
    """Query parameter validation for get_facilities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAiModelMetricsIdQueryParams(BaseModel):
    """Query parameter validation for get_ai_model_metrics_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTrialMatchesIdQueryParams(BaseModel):
    """Query parameter validation for get_trial_matches_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFacilitiesIdQueryParams(BaseModel):
    """Query parameter validation for delete_facilities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAiModelMetricsIdQueryParams(BaseModel):
    """Query parameter validation for delete_ai_model_metrics_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTrialMatchesIdQueryParams(BaseModel):
    """Query parameter validation for delete_trial_matches_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOutbreakAlertSpecimensIdQueryParams(BaseModel):
    """Query parameter validation for get_outbreak_alert_specimens_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAiModelDecisionsIdQueryParams(BaseModel):
    """Query parameter validation for get_ai_model_decisions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetResearchDocumentsIdQueryParams(BaseModel):
    """Query parameter validation for get_research_documents_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOutbreakAlertSpecimensIdQueryParams(BaseModel):
    """Query parameter validation for delete_outbreak_alert_specimens_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLabSpecimensIdQueryParams(BaseModel):
    """Query parameter validation for delete_lab_specimens_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAiModelDecisionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_ai_model_decisions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLabInstrumentsIdQueryParams(BaseModel):
    """Query parameter validation for get_lab_instruments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteResearchDocumentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_research_documents_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLabInstrumentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_lab_instruments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAlertNotificationRecipientsIdQueryParams(BaseModel):
    """Query parameter validation for get_alert_notification_recipients_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAuditLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_audit_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetClinicalTrialsIdQueryParams(BaseModel):
    """Query parameter validation for get_clinical_trials_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOutbreakAlertUnitsIdQueryParams(BaseModel):
    """Query parameter validation for get_outbreak_alert_units_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAlertNotificationRecipientsIdQueryParams(BaseModel):
    """Query parameter validation for delete_alert_notification_recipients_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOutbreakAlertUnitsIdQueryParams(BaseModel):
    """Query parameter validation for delete_outbreak_alert_units_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAuditLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_audit_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteClinicalTrialsIdQueryParams(BaseModel):
    """Query parameter validation for delete_clinical_trials_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTrialSitesIdQueryParams(BaseModel):
    """Query parameter validation for get_trial_sites_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTrialSitesIdQueryParams(BaseModel):
    """Query parameter validation for delete_trial_sites_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
