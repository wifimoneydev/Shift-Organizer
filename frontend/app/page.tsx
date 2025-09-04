"use client";

import Link from "next/link";

export default function Home() {
  return (
    <main className="flex flex-col items-center justify-center min-h-screen bg-gray-50">
      {/* App Title */}
      <h1 className="text-4xl font-bold text-green-700 mb-4">
        T2C Shift Organizer
      </h1>
      <p className="text-gray-600 text-lg mb-10 text-center max-w-lg">
        Manage staff shifts easily. Supervisors and staff can log in below to
        organize work schedules for Trash2Cash.
      </p>

      {/* Buttons */}
      <div className="flex gap-6">
        <Link
          href="/admin"
          className="px-6 py-3 rounded-lg bg-green-600 text-white font-semibold shadow hover:bg-green-700 transition"
        >
          Login as Admin
        </Link>
        <Link
          href="/staff"
          className="px-6 py-3 rounded-lg bg-white border border-green-600 text-green-700 font-semibold shadow hover:bg-green-50 transition"
        >
          Login as Staff
        </Link>
      </div>
    </main>
  );
}