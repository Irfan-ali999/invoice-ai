import { Bell, Search, User } from "lucide-react";

export default function Header() {
  return (
    <header className="h-16 border-b border-slate-800 bg-slate-900 px-6 flex items-center justify-between">
      {/* Search Input Bar */}
      <div className="relative w-72">
        <Search className="absolute left-3 top-2.5 w-4 h-4 text-slate-500" />
        <input
          type="text"
          placeholder="Search invoices, clients, vendors..."
          className="w-full pl-9 pr-4 py-1.5 bg-slate-950/60 border border-slate-850 rounded-lg text-sm text-slate-200 placeholder-slate-500 focus:outline-none focus:border-indigo-500 focus:ring-1 focus:ring-indigo-500 transition"
        />
      </div>

      {/* Header Actions */}
      <div className="flex items-center space-x-4">
        {/* Notifications Icon Button */}
        <button className="p-2 text-slate-400 hover:text-slate-200 hover:bg-slate-800 rounded-lg transition relative">
          <Bell className="w-5 h-5" />
          <span className="absolute top-1.5 right-1.5 w-2 h-2 bg-indigo-500 rounded-full" />
        </button>

        {/* Vertical Divider */}
        <div className="w-px h-6 bg-slate-850" />

        {/* User Profile Info Info */}
        <div className="flex items-center space-x-3 cursor-pointer">
          <div className="w-8 h-8 rounded-full bg-indigo-600/20 border border-indigo-500/40 flex items-center justify-center">
            <User className="w-4 h-4 text-indigo-400" />
          </div>
          <div className="hidden md:block text-left">
            <p className="text-xs font-semibold text-slate-200">John Doe, CPA</p>
            <p className="text-[10px] text-slate-500">Premium Account</p>
          </div>
        </div>
      </div>
    </header>
  );
}
