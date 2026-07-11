

export default function Footer() {
  return (
    <footer className="py-4 px-6 bg-slate-900 border-t border-slate-800 text-center flex items-center justify-between text-xs text-slate-500">
      <div>
        &copy; {new Date().getFullYear()} InvoiceAI Inc. All rights reserved.
      </div>
      <div className="flex space-x-4">
        <a href="#" className="hover:text-slate-400 transition">Privacy Policy</a>
        <span>&bull;</span>
        <a href="#" className="hover:text-slate-400 transition">Terms of Service</a>
        <span>&bull;</span>
        <span>Version 1.0.0</span>
      </div>
    </footer>
  );
}
