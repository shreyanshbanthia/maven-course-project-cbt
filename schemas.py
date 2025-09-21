"""
CBT Deep Research System - Data Schemas
All Pydantic models and data structures for the CBT treatment planning system
"""

from typing import List, Dict, Any, Optional
from enum import Enum
from pydantic import BaseModel, Field

# ─────────────────────────────────────────────────────────────
# Core Enums
# ─────────────────────────────────────────────────────────────

class Severity(Enum):
    MILD = "Mild"
    MODERATE = "Moderate" 
    SEVERE = "Severe"
    NOT_SPECIFIED = "Not Specified"

# ─────────────────────────────────────────────────────────────
# Core Data Models (Original)
# ─────────────────────────────────────────────────────────────

class ExtractedCase(BaseModel):
    """Structured representation of extracted case data"""
    # Demographics
    patient_id: str = Field(default="Unknown")
    age: Optional[int] = None
    gender_identity: Optional[str] = None
    living_situation: Optional[str] = None
    employment_status: Optional[str] = None
    
    # Clinical Presentation  
    presenting_problems: List[str] = Field(default_factory=list)
    dsm5_diagnoses: List[Dict[str, str]] = Field(default_factory=list)
    current_symptoms: Dict[str, Optional[List[str]]] = Field(default_factory=dict, description="Symptoms by category - use empty arrays [] not null for missing categories")
    recent_stressors: List[str] = Field(default_factory=list)
    
    # Background
    family_background: Optional[str] = None
    childhood_experiences: Optional[str] = None
    treatment_history: Optional[str] = None
    medications: Optional[List[str]] = Field(default=None, description="List of medications or empty list if none")
    
    # Patterns
    cognitive_patterns: List[str] = Field(default_factory=list)
    behavioral_patterns: List[str] = Field(default_factory=list)
    maintaining_factors: Optional[Dict[str, str]] = Field(default=None, description="Dict of maintaining factors or null if unknown")
    
    # Strengths & Preferences
    strengths: List[str] = Field(default_factory=list)
    social_supports: Optional[List[str]] = None
    therapist_preferences: Optional[Dict[str, str]] = Field(default=None, description="Dict with therapy preferences or null if unknown")
    
    # Meta Information  
    clinical_notes: str = ""  # Rich contextual information not captured elsewhere

class TreatmentPlan(BaseModel):
    """Structured CBT treatment plan output"""
    # Metadata
    case_id: str
    generation_confidence: str  # High/Medium/Low based on data completeness
    missing_data_impact: List[str]  # How missing data affects the plan
    
    # Core Plan Components
    therapist_matching: Dict[str, Any]
    treatment_phases: Dict[str, Dict[str, Any]]  # Structured by phase
    
    # Interventions
    cognitive_interventions: List[Dict[str, Any]]
    behavioral_interventions: List[Dict[str, Any]]
    experiential_interventions: Optional[List[Dict[str, Any]]]
    
    # Support Components
    psychoeducation_topics: List[str]
    homework_assignments: Dict[str, List[str]]  # By phase
    progress_measures: List[str]
    
    # Special Considerations
    risk_factors: List[str]
    contraindications: List[str]
    cultural_adaptations: Optional[List[str]]
    
    # Resources & Timeline
    resources: List[Dict[str, str]]
    estimated_duration: str
    session_frequency: str
    
    # Clinical Recommendations
    referral_recommendations: Optional[List[str]]
    medication_consultation: bool
    family_involvement: Optional[str]

# ─────────────────────────────────────────────────────────────
# Individual Agent Output Schemas
# ─────────────────────────────────────────────────────────────

class ExtractionOutput(BaseModel):
    """Output from Clinical Data Extractor Agent"""
    extracted_case: ExtractedCase
    confidence_scores: Dict[str, float] = Field(description="Confidence scores for each extracted category")
    missing_fields: List[str] = Field(description="List of critical missing data points")
    web_research_citations: List[str] = Field(description="Sources used for verification")
    extraction_warnings: List[str] = Field(description="Warnings about data quality or gaps")
    verification_notes: Optional[str] = Field(default=None, description="Notes from web verification of diagnostic criteria")

class AnalysisOutput(BaseModel):
    """Output from Case Analyst Agent"""
    primary_targets: List[Dict[str, Any]] = Field(description="Primary treatment targets with rationale")
    secondary_targets: List[Dict[str, Any]] = Field(description="Secondary treatment targets")
    risk_factors: List[Dict[str, str]] = Field(description="Risk factors with severity and management notes")
    treatment_readiness: Dict[str, Any] = Field(description="Assessment of readiness and barriers")
    treatment_sequencing: List[str] = Field(description="Recommended order of interventions")
    evidence_sources: List[str] = Field(description="Research sources supporting the analysis")
    missing_data_impact: List[str] = Field(description="How missing data affects treatment planning")
    safety_considerations: List[str] = Field(description="Safety factors requiring attention")

class ProtocolOutput(BaseModel):
    """Output from Protocol Researcher Agent"""
    primary_protocol: Dict[str, Any] = Field(description="Main recommended CBT protocol")
    alternative_protocols: List[Dict[str, Any]] = Field(description="Alternative or adjunct protocols")
    effectiveness_data: Dict[str, Any] = Field(description="Evidence base and effectiveness rates")
    protocol_modifications: List[str] = Field(description="Needed modifications for this case")
    contraindications: List[str] = Field(description="Protocol contraindications identified")
    research_citations: List[str] = Field(description="Recent research supporting recommendations")
    implementation_notes: List[str] = Field(description="Practical implementation considerations")
    transdiagnostic_options: List[str] = Field(description="Flexible approaches for complex cases")

class InterventionOutput(BaseModel):
    """Output from Intervention Designer Agent"""
    cognitive_interventions: List[Dict[str, Any]] = Field(description="Specific cognitive techniques")
    behavioral_interventions: List[Dict[str, Any]] = Field(description="Specific behavioral techniques")
    experiential_interventions: List[Dict[str, Any]] = Field(description="Experiential and mindfulness techniques")
    skills_training_modules: List[Dict[str, Any]] = Field(description="Skills training components")
    intervention_rationale: Dict[str, str] = Field(description="Rationale for each intervention type")
    implementation_guidance: Dict[str, List[str]] = Field(description="Step-by-step implementation")
    materials_needed: List[str] = Field(description="Required materials and resources")
    homework_components: Dict[str, List[str]] = Field(description="Homework assignments by intervention")
    effectiveness_evidence: Dict[str, str] = Field(description="Evidence base for each intervention")
    cultural_adaptations: Optional[List[str]] = Field(description="Cultural modification suggestions")

class SynthesisOutput(BaseModel):
    """Output from Treatment Plan Synthesizer Agent"""
    treatment_plan: TreatmentPlan = Field(description="Complete synthesized treatment plan")
    integration_notes: List[str] = Field(description="How components were integrated")
    evidence_summary: Dict[str, List[str]] = Field(description="Evidence base for major decisions")
    flexibility_points: List[str] = Field(description="Areas where plan can be adapted")
    outcome_predictions: Dict[str, str] = Field(description="Predicted outcomes and timelines")
    monitoring_recommendations: List[str] = Field(description="How to monitor progress and adjust")
    research_gaps: Optional[List[str]] = Field(description="Areas needing more research attention")
    confidence_assessment: Dict[str, str] = Field(description="Confidence levels for different plan components")

# ─────────────────────────────────────────────────────────────
# Helper Models
# ─────────────────────────────────────────────────────────────

class Citation(BaseModel):
    """Research citation model"""
    title: str
    authors: Optional[str]
    journal: Optional[str]
    year: Optional[int]
    url: Optional[str]
    relevance_note: str

class Intervention(BaseModel):
    """Individual intervention model"""
    name: str
    target: str
    technique: str
    rationale: str
    implementation_steps: List[str]
    materials: List[str]
    homework: Optional[str]
    effectiveness_rating: Optional[str]
    contraindications: Optional[List[str]]

class TreatmentTarget(BaseModel):
    """Treatment target model"""
    target_name: str
    priority: str  # Primary, Secondary, Tertiary
    severity: str
    evidence_base: str
    interventions: List[str]
    expected_timeline: Optional[str]
