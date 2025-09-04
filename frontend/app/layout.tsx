import "./globals.css";

export const metadata = {
  title: "Trash2Cash",
  description: "Exchange your recyclables for instant cash",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body className="bg-gray-50 text-gray-900 font-sans">
        <header className="border-b bg-white px-6 py-4 shadow-sm">
          <nav className="max-w-6xl mx-auto flex justify-between items-center">
            <h1 className="text-xl font-bold text-green-600">Trash2Cash</h1>
            <ul className="flex gap-6">
              <li><a href="/" className="hover:text-green-600">Home</a></li>
              <li><a href="/about" className="hover:text-green-600">About</a></li>
              <li><a href="/contact" className="hover:text-green-600">Contact</a></li>
              <li><a href="/t2c" className="hover:text-green-600">Get Started</a></li>
            </ul>
          </nav>
        </header>
        <main className="max-w-6xl mx-auto p-6">{children}</main>
        <footer className="border-t bg-white py-6 text-center text-sm text-gray-500">
          © {new Date().getFullYear()} Trash2Cash. All rights reserved.
        </footer>
      </body>
    </html>
  );
}