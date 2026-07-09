export interface User {
  id: number;
  email: string;
  full_name: string;
  is_active: boolean;
}

export interface Project {
  id: number;
  title: string;
  description: string;
  owner_id: number;
  created_at: string;
  updated_at: string;
}

export interface DriftEvent {
  id: number;
  project_id: number;
  score: number;
  classification: string;
  evidence_snippets: string;
  created_at: string;
}

export interface SupplyNode {
  id: number;
  name: string;
  location: string;
  node_type: string;
  geopolitical_risk: number;
  created_at: string;
}

export interface RiskScore {
  id: number;
  project_id: number;
  score_type: string;
  score: number;
  timestamp: string;
}

export interface Alert {
  id: number;
  project_id: number;
  alert_type: string;
  message: string;
  severity: string;
  is_resolved: boolean;
  created_at: string;
}

export interface IntentGraph {
  id: number;
  project_id: number;
  graph_data: Record<string, unknown>;
  created_at: string;
}

export interface ConsortiumEntry {
  id: number;
  project_id: number;
  encrypted_data: string;
  commitment_hash: string;
  created_at: string;
}
