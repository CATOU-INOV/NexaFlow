"use client";
import { useState, useEffect, useCallback } from 'react';
import InvoiceTable from '@/components/crm/InvoiceTable';
import { Invoice } from '@/types';
import { Download, Search } from 'lucide-react';
import { docService } from '@/services/docService';

const PA_STATUSES = ['', 'ACCEPTEE', 'REJETEE', 'EN_ATTENTE', 'PAYEE', 'LITIGE', 'INCONNU'];
const PLATFORMS   = ['', 'UPLOAD', 'GED', 'PRIM', 'MEWS', 'NEXA', 'SAT1', 'SAT2', 'ISIE'];

export default function CRMPage() {
  const [invoices, setInvoices]   = useState<Invoice[]>([]);
  const [total, setTotal]         = useState(0);
  const [loading, setLoading]     = useState(true);
  const [search, setSearch]       = useState('');
  const [paStatus, setPaStatus]   = useState('');
  const [platform, setPlatform]   = useState('');
  const [page, setPage]           = useState(0);
  const limit = 50;

  const load = useCallback(() => {
    setLoading(true);
    docService.getInvoices({ search, pa_status: paStatus, platform, limit, skip: page * limit })
      .then(res => { setInvoices(res.data); setTotal(res.total); })
      .catch(err => console.error(err))
      .finally(() => setLoading(false));
  }, [search, paStatus, platform, page]);

  useEffect(() => { load(); }, [load]);

  const totalPages = Math.ceil(total / limit);

  return (
    <div className="p-8 max-w-7xl mx-auto space-y-6">
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-gray-900">Espace Métier</h1>
          <p className="text-gray-500">{total.toLocaleString()} factures dans MongoDB</p>
        </div>
        <button className="flex items-center gap-2 px-4 py-2 border rounded-lg hover:bg-gray-50 text-sm font-medium">
          <Download size={18} /> Exporter CSV
        </button>
      </div>

      {/* Filtres */}
      <div className="flex flex-wrap gap-3">
        <div className="relative">
          <Search size={16} className="absolute left-3 top-1/2 -translate-y-1/2 text-gray-400" />
          <input
            className="pl-9 pr-4 py-2 border rounded-lg text-sm w-64 focus:outline-none focus:ring-2 focus:ring-blue-500"
            placeholder="ID, émetteur, destinataire..."
            value={search}
            onChange={e => { setSearch(e.target.value); setPage(0); }}
          />
        </div>
        <select
          className="px-3 py-2 border rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
          value={paStatus}
          onChange={e => { setPaStatus(e.target.value); setPage(0); }}
        >
          <option value="">Tous les statuts PA</option>
          {PA_STATUSES.filter(Boolean).map(s => <option key={s} value={s}>{s}</option>)}
        </select>
        <select
          className="px-3 py-2 border rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
          value={platform}
          onChange={e => { setPlatform(e.target.value); setPage(0); }}
        >
          <option value="">Toutes les plateformes</option>
          {PLATFORMS.filter(Boolean).map(p => <option key={p} value={p}>{p}</option>)}
        </select>
      </div>

      {loading ? (
        <p className="text-sm text-gray-400 py-8 text-center">Chargement...</p>
      ) : (
        <InvoiceTable invoices={invoices} />
      )}

      {/* Pagination */}
      {totalPages > 1 && (
        <div className="flex items-center justify-between text-sm text-gray-500">
          <span>Page {page + 1} / {totalPages} ({total.toLocaleString()} résultats)</span>
          <div className="flex gap-2">
            <button
              disabled={page === 0}
              onClick={() => setPage(p => p - 1)}
              className="px-3 py-1 border rounded-lg disabled:opacity-40 hover:bg-gray-50"
            >Précédent</button>
            <button
              disabled={page >= totalPages - 1}
              onClick={() => setPage(p => p + 1)}
              className="px-3 py-1 border rounded-lg disabled:opacity-40 hover:bg-gray-50"
            >Suivant</button>
          </div>
        </div>
      )}
    </div>
  );
}
