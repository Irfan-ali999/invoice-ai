import { Link, useLocation } from "react-router-dom";
import { 
  FileText, 
  LayoutDashboard, 
  UploadCloud, 
  Settings, 
  LogOut,
  Users
} from "lucide-react";

export default function Sidebar() {
  const location = useLocation();

  const menuItems = [
    { name: "Dashboard", path: "/", icon: LayoutDashboard },
    { name: "Upload Invoices", path: "/upload", icon: UploadCloud },
    { name: "Clients", path: "/clients", icon: Users },
    { name: "Settings", path: "/settings", icon: Settings },
  ];

  return (
    <aside className="w-64 bg-slate-900 border-r border-slate-800 flex flex-col h-full">
      {/* Sidebar Header Brand */}
      <div className="h-16 flex items-center px-6 border-b border-slate-800 space-x-3">
        <div className="w-8 h-8 bg-gradient-to-tr from-indigo-500 to-violet-500 rounded-lg flex items-center justify-center">
          <FileText className="w-4 h-4 text-white" />
        </div>
        <span className="font-bold text-slate-100 text-lg tracking-tight">InvoiceAI</span>
      </div>

      {/* Navigation Links */}
      <nav className="flex-1 px-4 py-6 space-y-1.5">
        {menuItems.map((item) => {
          const isActive = location.pathname === item.path;
          const Icon = item.icon;
          return (
            <Link
              key={item.name}
              to={item.path}
              className={`flex items-center space-x-3 px-4 py-2.5 rounded-xl text-sm font-medium transition ${
                isActive 
                  ? "bg-indigo-600/15 text-indigo-400 border border-indigo-500/20" 
                  : "text-slate-400 hover:bg-slate-800/60 hover:text-slate-200 border border-transparent"
              }`}
            >
              <Icon className="w-5 h-5" />
              <span>{item.name}</span>
            </Link>
          );
        })}
      </nav>

      {/* Sidebar Footer Logout */}
      <div className="p-4 border-t border-slate-800">
        <Link
          to="/login"
          className="flex items-center space-x-3 px-4 py-2.5 text-slate-400 hover:text-rose-400 rounded-xl text-sm font-medium transition"
        >
          <LogOut className="w-5 h-5" />
          <span>Log Out</span>
        </Link>
      </div>
    </aside>
  );
}
