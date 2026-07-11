import { 
  UploadCloud, 
  FileText, 
  TrendingUp, 
  CheckCircle, 
  AlertTriangle,
  ArrowUpRight,
  Download
} from "lucide-react";

export default function Dashboard() {
  // Mock invoice data
  const recentInvoices = [
    { id: "INV-2026-001", vendor: "Amazon Web Services", date: "2026-07-10", total: "$1,240.50", status: "Extracted" },
    { id: "INV-2026-002", vendor: "Slack Technologies", date: "2026-07-08", total: "$340.00", status: "Pending Audit" },
    { id: "INV-2026-003", vendor: "Google Cloud Platform", date: "2026-07-05", total: "$2,890.10", status: "Extracted" },
    { id: "INV-2026-004", vendor: "Adobe Creative Cloud", date: "2026-07-01", total: "$89.99", status: "Error" },
  ];

  return (
    <div className="space-y-6">
      {/* Top Banner / Welcome Section */}
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-slate-100">CPA Invoice Hub</h1>
          <p className="text-sm text-slate-400">Review, audit, and extract transactional parameters with AI OCR.</p>
        </div>
        
        {/* Mock Export Button */}
        <button className="flex items-center space-x-2 px-4 py-2 bg-indigo-600 hover:bg-indigo-500 rounded-xl text-sm font-medium transition active:scale-[0.98] shadow-lg shadow-indigo-600/15 text-white w-fit">
          <Download className="w-4 h-4" />
          <span>Export All to Excel</span>
        </button>
      </div>

      {/* Metrics Cards Layer */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        {/* Metric 1 */}
        <div className="bg-slate-900 border border-slate-800/80 rounded-2xl p-5 flex items-center justify-between">
          <div>
            <span className="text-xs font-medium text-slate-400">Total Invoices</span>
            <h3 className="text-2xl font-bold text-slate-100 mt-1">1,248</h3>
            <span className="text-[10px] text-emerald-400 flex items-center mt-1">
              <TrendingUp className="w-3 h-3 mr-1" /> +12.5% this month
            </span>
          </div>
          <div className="w-10 h-10 rounded-xl bg-indigo-500/10 flex items-center justify-center border border-indigo-500/20 text-indigo-400">
            <FileText className="w-5 h-5" />
          </div>
        </div>

        {/* Metric 2 */}
        <div className="bg-slate-900 border border-slate-800/80 rounded-2xl p-5 flex items-center justify-between">
          <div>
            <span className="text-xs font-medium text-slate-400">Extracted Total</span>
            <h3 className="text-2xl font-bold text-slate-100 mt-1">$45,280</h3>
            <span className="text-[10px] text-slate-500 mt-1 block">From 32 unique vendors</span>
          </div>
          <div className="w-10 h-10 rounded-xl bg-violet-500/10 flex items-center justify-center border border-violet-500/20 text-violet-400">
            <ArrowUpRight className="w-5 h-5" />
          </div>
        </div>

        {/* Metric 3 */}
        <div className="bg-slate-900 border border-slate-800/80 rounded-2xl p-5 flex items-center justify-between">
          <div>
            <span className="text-xs font-medium text-slate-400">Pending Audits</span>
            <h3 className="text-2xl font-bold text-slate-100 mt-1">8</h3>
            <span className="text-[10px] text-amber-400 mt-1 block">Requires accountant approval</span>
          </div>
          <div className="w-10 h-10 rounded-xl bg-amber-500/10 flex items-center justify-center border border-amber-500/20 text-amber-400">
            <AlertTriangle className="w-5 h-5" />
          </div>
        </div>

        {/* Metric 4 */}
        <div className="bg-slate-900 border border-slate-800/80 rounded-2xl p-5 flex items-center justify-between">
          <div>
            <span className="text-xs font-medium text-slate-400">Accuracy Rate</span>
            <h3 className="text-2xl font-bold text-slate-100 mt-1">98.6%</h3>
            <span className="text-[10px] text-emerald-400 flex items-center mt-1">
              <CheckCircle className="w-3 h-3 mr-1" /> AI models optimized
            </span>
          </div>
          <div className="w-10 h-10 rounded-xl bg-emerald-500/10 flex items-center justify-center border border-emerald-500/20 text-emerald-400">
            <CheckCircle className="w-5 h-5" />
          </div>
        </div>
      </div>

      {/* Main Workspace Layout */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Left Side: Upload Dropzone Dropzone */}
        <div className="lg:col-span-1 bg-slate-900 border border-slate-800 rounded-2xl p-6 flex flex-col justify-between">
          <div>
            <h2 className="text-lg font-bold text-slate-200">Process Documents</h2>
            <p className="text-xs text-slate-400 mt-1">Upload files to run OCR and extract structured fields.</p>
            
            <div className="border border-dashed border-slate-800 hover:border-indigo-500/60 rounded-xl p-8 flex flex-col items-center justify-center cursor-pointer bg-slate-950/40 hover:bg-indigo-500/5 transition mt-6 group">
              <UploadCloud className="w-10 h-10 text-slate-600 group-hover:text-indigo-400 transition" />
              <span className="text-xs font-semibold text-slate-300 mt-4 group-hover:text-slate-100">Drag & Drop Invoices</span>
              <span className="text-[10px] text-slate-500 mt-1">Supports PDF, JPG, PNG up to 10MB</span>
              <button className="mt-6 px-4 py-1.5 bg-slate-850 hover:bg-slate-800 text-xs font-medium rounded-lg text-slate-300 border border-slate-850">
                Browse Files
              </button>
            </div>
          </div>

          <div className="text-[11px] text-slate-500 mt-6 border-t border-slate-850 pt-4 flex justify-between">
            <span>Powered by OpenAI & Tesseract</span>
            <span className="text-indigo-400 hover:underline cursor-pointer">Configure OCR</span>
          </div>
        </div>

        {/* Right Side: Recent Extraction Submissions */}
        <div className="lg:col-span-2 bg-slate-900 border border-slate-800 rounded-2xl p-6 flex flex-col">
          <h2 className="text-lg font-bold text-slate-200">Recent Extractions</h2>
          <p className="text-xs text-slate-400 mt-1">Status of recently parsed invoice records.</p>
          
          <div className="overflow-x-auto mt-6 flex-1">
            <table className="w-full text-left text-sm">
              <thead>
                <tr className="border-b border-slate-800 text-slate-400 text-xs uppercase tracking-wider">
                  <th className="py-3 px-4 font-semibold">Invoice ID</th>
                  <th className="py-3 px-4 font-semibold">Vendor</th>
                  <th className="py-3 px-4 font-semibold">Parsed Date</th>
                  <th className="py-3 px-4 font-semibold">Total</th>
                  <th className="py-3 px-4 font-semibold text-right">Status</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-800/50">
                {recentInvoices.map((inv) => (
                  <tr key={inv.id} className="hover:bg-slate-850/30 transition text-slate-300">
                    <td className="py-3.5 px-4 font-mono text-xs font-semibold text-indigo-400">{inv.id}</td>
                    <td className="py-3.5 px-4 font-medium text-slate-200">{inv.vendor}</td>
                    <td className="py-3.5 px-4 text-xs text-slate-400">{inv.date}</td>
                    <td className="py-3.5 px-4 font-semibold text-slate-200">{inv.total}</td>
                    <td className="py-3.5 px-4 text-right">
                      <span className={`inline-flex items-center px-2 py-0.5 rounded-full text-[10px] font-semibold ${
                        inv.status === "Extracted" 
                          ? "bg-emerald-500/10 text-emerald-400 border border-emerald-500/20" 
                          : inv.status === "Pending Audit"
                          ? "bg-amber-500/10 text-amber-400 border border-amber-500/20"
                          : "bg-rose-500/10 text-rose-400 border border-rose-500/20"
                      }`}>
                        {inv.status}
                      </span>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
  );
}
