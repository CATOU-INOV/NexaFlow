"use client";
import { Invoice } from '@/types';

interface Props {
  invoices: Invoice[];
}

export default function InvoiceTable({ invoices }: Props) {
  if (invoices.length === 0) {
    return <p className="text-sm text-gray-400 py-8 text-center">Aucune facture trouvée.</p>;
  }

  return (
    <div className="bg-white rounded-xl border border-gray-200 shadow-sm overflow-x-auto">
      <table className="w-full text-left border-collapse text-sm">
        <thead className="bg-gray-50 border-b border-gray-200">
          <tr>
            <th className="px-4 py-3 text-xs font-semibold text-gray-500 uppercase">ID Facture</th>
            <th className="px-4 py-3 text-xs font-semibold text-gray-500 uppercase">Émetteur</th>
            <th className="px-4 py-3 text-xs font-semibold text-gray-500 uppercase">Destinataire</th>
            <th className="px-4 py-3 text-xs font-semibold text-gray-500 uppercase">Plateforme</th>
            <th className="px-4 py-3 text-xs font-semibold text-gray-500 uppercase">Montant TTC</th>
            <th className="px-4 py-3 text-xs font-semibold text-gray-500 uppercase">Statut PA</th>
            <th className="px-4 py-3 text-xs font-semibold text-gray-500 uppercase">Date</th>
          </tr>
        </thead>
        <tbody className="divide-y divide-gray-100">
          {invoices.map((inv) => (
            <tr key={inv.invoice_id} className="hover:bg-gray-50 transition-colors">
              <td className="px-4 py-3">
                <code className="text-xs bg-gray-100 px-2 py-1 rounded text-gray-700">{inv.invoice_id}</code>
              </td>
              <td className="px-4 py-3 font-medium text-gray-900">{inv.issuer_name || '—'}</td>
              <td className="px-4 py-3 text-gray-600">{inv.recipient_name || '—'}</td>
              <td className="px-4 py-3">
                <span className="text-xs bg-blue-50 text-blue-700 px-2 py-1 rounded-full font-medium">
                  {inv.source_platform || '—'}
                </span>
              </td>
              <td className="px-4 py-3 font-semibold text-gray-900">
                {inv.amount_ttc != null
                  ? inv.amount_ttc.toLocaleString('fr-FR', { style: 'currency', currency: inv.currency || 'EUR' })
                  : '—'}
              </td>
              <td className="px-4 py-3"><PaStatusBadge status={inv.pa_status} /></td>
              <td className="px-4 py-3 text-gray-500">
                {inv.issue_date ? new Date(inv.issue_date).toLocaleDateString('fr-FR') : '—'}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

function PaStatusBadge({ status }: { status: string }) {
  const styles: Record<string, string> = {
    ACCEPTEE:   'bg-green-100 text-green-700',
    PAYEE:      'bg-emerald-100 text-emerald-700',
    REJETEE:    'bg-red-100 text-red-700',
    LITIGE:     'bg-orange-100 text-orange-700',
    EN_ATTENTE: 'bg-yellow-100 text-yellow-700',
  };
  const cls = styles[status] ?? 'bg-gray-100 text-gray-600';
  return (
    <span className={`inline-flex items-center px-2.5 py-1 rounded-full text-xs font-medium ${cls}`}>
      {status || 'INCONNU'}
    </span>
  );
}
