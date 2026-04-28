export interface Invoice {
  invoice_id: string;
  invoice_type: string;
  source_platform: string;
  issue_date: string;
  amount_ht: number;
  amount_ttc: number;
  currency: string;
  issuer_name: string;
  issuer_siren: string;
  recipient_name: string;
  recipient_siren: string | null;
  pa_status: string;
  workflow_status: string;
}

export type DocStatus = 'bronze' | 'silver' | 'gold';
export type DocType = 'invoice' | 'quote' | 'purchase_order';

export interface Anomaly {
  field: string;
  message: string;
  severity?: 'error' | 'warning';
}

export interface AdminDocument {
  id: string;
  filename: string;
  fileUrl: string;
  type: DocType;
  status: DocStatus;
  uploadDate: string;
  extractedData: {
    [key: string]: string | number | boolean | null | undefined;
  };
  anomalies: Anomaly[];
}