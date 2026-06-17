from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text as text_sql, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class AdverseEvents(Base):
    __tablename__ = "adverse_events"

    id = Column(Integer, primary_key=True, autoincrement=True)
    trial_id = Column(Integer)
    patient_id = Column(Integer)
    reported_by_user_id = Column(Integer, nullable=True)
    event_description = Column(String)
    severity = Column(String)
    is_serious = Column(Integer, nullable=True)
    is_related_to_treatment = Column(Integer, nullable=True)
    onset_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    resolution_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    status = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class AiModelDecisions(Base):
    __tablename__ = "ai_model_decisions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    ai_model_id = Column(Integer)
    entity_type = Column(String)
    entity_id = Column(Integer)
    confidence_score = Column(Float, nullable=True)
    input_features = Column(String, nullable=True)
    output_result = Column(String, nullable=True)
    was_overridden = Column(Integer, nullable=True)
    override_reason = Column(String, nullable=True)
    overridden_by_user_id = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class AiModelMetrics(Base):
    __tablename__ = "ai_model_metrics"

    id = Column(Integer, primary_key=True, autoincrement=True)
    ai_model_id = Column(Integer)
    metric_name = Column(String)
    metric_value = Column(Float)
    evaluation_period_start_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    evaluation_period_end_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    notes = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class AiModels(Base):
    __tablename__ = "ai_models"

    id = Column(Integer, primary_key=True, autoincrement=True)
    model_name = Column(String)
    model_version = Column(String)
    module = Column(String)
    description = Column(String, nullable=True)
    is_active = Column(Integer, nullable=True)
    deployed_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    deprecated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class AlertNotificationRecipients(Base):
    __tablename__ = "alert_notification_recipients"

    id = Column(Integer, primary_key=True, autoincrement=True)
    alert_notification_id = Column(Integer)
    user_id = Column(Integer)
    is_acknowledged = Column(Integer, nullable=True)
    acknowledged_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    escalated_to_user_id = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class AlertNotifications(Base):
    __tablename__ = "alert_notifications"

    id = Column(Integer, primary_key=True, autoincrement=True)
    alert_type = Column(String)
    severity = Column(String)
    title = Column(String)
    message = Column(String)
    source_entity_type = Column(String, nullable=True)
    source_entity_id = Column(Integer, nullable=True)
    is_broadcast = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class AmrTrendSnapshots(Base):
    __tablename__ = "amr_trend_snapshots"

    id = Column(Integer, primary_key=True, autoincrement=True)
    facility_id = Column(Integer)
    unit_name = Column(String, nullable=True)
    organism = Column(String)
    antibiotic = Column(String)
    resistance_rate = Column(Float)
    total_isolates = Column(Integer)
    resistant_isolates = Column(Integer)
    snapshot_period_start_dt = Column(DateTime, server_default=text_sql("now()"))
    snapshot_period_end_dt = Column(DateTime, server_default=text_sql("now()"))
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class AuditLogs(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, nullable=True)
    action_type = Column(String)
    entity_type = Column(String)
    entity_id = Column(Integer, nullable=True)
    previous_value = Column(String, nullable=True)
    new_value = Column(String, nullable=True)
    ip_address = Column(String, nullable=True)
    user_agent = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class ClinicalTrials(Base):
    __tablename__ = "clinical_trials"

    id = Column(Integer, primary_key=True, autoincrement=True)
    protocol_number = Column(String)
    title = Column(String)
    sponsor = Column(String, nullable=True)
    phase = Column(String, nullable=True)
    therapeutic_area = Column(String, nullable=True)
    inclusion_criteria = Column(String, nullable=True)
    exclusion_criteria = Column(String, nullable=True)
    enrollment_target = Column(Integer, nullable=True)
    enrolled_count = Column(Integer, nullable=True)
    status = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Facilities(Base):
    __tablename__ = "facilities"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    facility_type = Column(String, nullable=True)
    address_line1 = Column(String, nullable=True)
    address_line2 = Column(String, nullable=True)
    city = Column(String, nullable=True)
    state_province = Column(String, nullable=True)
    postal_code = Column(String, nullable=True)
    country = Column(String, nullable=True)
    contact_email = Column(String, nullable=True)
    contact_phone = Column(String, nullable=True)
    is_active = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class IntegrationConnections(Base):
    __tablename__ = "integration_connections"

    id = Column(Integer, primary_key=True, autoincrement=True)
    facility_id = Column(Integer)
    integration_type = Column(String)
    system_name = Column(String)
    endpoint_url = Column(String, nullable=True)
    auth_method = Column(String, nullable=True)
    connection_status = Column(String)
    last_sync_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    config_json = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class KpiSnapshots(Base):
    __tablename__ = "kpi_snapshots"

    id = Column(Integer, primary_key=True, autoincrement=True)
    facility_id = Column(Integer)
    kpi_category = Column(String)
    kpi_name = Column(String)
    kpi_value = Column(Float)
    unit_of_measure = Column(String, nullable=True)
    snapshot_period_start_dt = Column(DateTime, server_default=text_sql("now()"))
    snapshot_period_end_dt = Column(DateTime, server_default=text_sql("now()"))
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class LabInstruments(Base):
    __tablename__ = "lab_instruments"

    id = Column(Integer, primary_key=True, autoincrement=True)
    facility_id = Column(Integer)
    instrument_name = Column(String)
    instrument_type = Column(String, nullable=True)
    serial_number = Column(String, nullable=True)
    integration_connection_id = Column(Integer, nullable=True)
    status = Column(String)
    last_heartbeat_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class LabSpecimens(Base):
    __tablename__ = "lab_specimens"

    id = Column(Integer, primary_key=True, autoincrement=True)
    patient_id = Column(Integer)
    accession_number = Column(String)
    specimen_type = Column(String)
    collection_dt = Column(DateTime, server_default=text_sql("now()"))
    organism_identified = Column(String, nullable=True)
    ai_identification_confidence = Column(Float, nullable=True)
    antibiogram = Column(String, nullable=True)
    result_status = Column(String)
    signed_out_by = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class OutbreakAlertSpecimens(Base):
    __tablename__ = "outbreak_alert_specimens"

    id = Column(Integer, primary_key=True, autoincrement=True)
    outbreak_alert_id = Column(Integer)
    specimen_id = Column(Integer)
    linked_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class OutbreakAlertUnits(Base):
    __tablename__ = "outbreak_alert_units"

    id = Column(Integer, primary_key=True, autoincrement=True)
    outbreak_alert_id = Column(Integer)
    facility_id = Column(Integer)
    unit_name = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class OutbreakAlerts(Base):
    __tablename__ = "outbreak_alerts"

    id = Column(Integer, primary_key=True, autoincrement=True)
    pathogen = Column(String)
    organism_type = Column(String, nullable=True)
    case_count = Column(Integer)
    genomic_cluster_id = Column(String, nullable=True)
    severity = Column(String)
    detection_method = Column(String)
    status = Column(String)
    recommended_protocol = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    resolved_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Patients(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, autoincrement=True)
    mrn = Column(String)
    full_name = Column(String)
    date_of_birth = Column(String, nullable=True)
    sex = Column(String, nullable=True)
    ethnicity = Column(String, nullable=True)
    diagnosis_codes = Column(String, nullable=True)
    current_medications = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class ResearchDocuments(Base):
    __tablename__ = "research_documents"

    id = Column(Integer, primary_key=True, autoincrement=True)
    trial_id = Column(Integer)
    document_type = Column(String)
    title = Column(String)
    version = Column(String, nullable=True)
    file_path = Column(String, nullable=True)
    uploaded_by_user_id = Column(Integer, nullable=True)
    status = Column(String)
    approved_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class TrialMatches(Base):
    __tablename__ = "trial_matches"

    id = Column(Integer, primary_key=True, autoincrement=True)
    patient_id = Column(Integer)
    trial_id = Column(Integer)
    eligibility_score = Column(Float, nullable=True)
    criterion_breakdown = Column(String, nullable=True)
    match_status = Column(String)
    assigned_coordinator_id = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class TrialSites(Base):
    __tablename__ = "trial_sites"

    id = Column(Integer, primary_key=True, autoincrement=True)
    trial_id = Column(Integer)
    facility_id = Column(Integer)
    site_status = Column(String)
    activation_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    principal_investigator_id = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class UserProfiles(Base):
    __tablename__ = "user_profiles"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    full_name = Column(String)
    role = Column(String)
    facility_id = Column(Integer, nullable=True)
    notification_preferences = Column(String, nullable=True)
    last_login_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String)
    password = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


