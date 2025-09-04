"use client";

import { useState } from "react";

type Staff = {
  id: number;
  name: string;
  availability: number[];
};

export default function AdminPortal() {
  // Mock staff data (later from backend)
  const [staffList, setStaffList] = useState<Staff[]>([
    { id: 1, name: "John Doe", availability: [2, 5, 12, 18] },
    { id: 2, name: "Mary Jane", availability: [1, 3, 9, 15, 20] },
    { id: 3, name: "Michael Lee", availability: [4, 10, 14, 22, 28] },
  ]);

  const today = new Date();
  const year = today.getFullYear();
  const month = today.toLocaleString("default", { month: "long" });

  return (
    <div className="min-h-screen bg-gradient-to-b from-green-50 to-white text-gray-900 p-8">
      {/* Header */}
      <header className="mb-8">
        <h1 className="text-3xl font-bold text-green-700">Admin Portal</h1>
        <p className="text-gray-600">
          View and manage staff availability for <b>{month} {year}</b>.
        </p>
      </header>

      {/* Staff List */}
      <div className="max-w-4xl mx-auto grid gap-6">
        {staffList.map((staff) => (
          <div
            key={staff.id}
            className="p-6 bg-white rounded-2xl shadow hover:shadow-lg transition"
          >
            <div className="flex justify-between items-center mb-4">
              <h2 className="text-lg font-semibold">{staff.name}</h2>
              <span className="text-sm text-gray-500">
                {staff.availability.length} days selected
              </span>
            </div>

            {/* Availability preview */}
            <div className="flex flex-wrap gap-2">
              {staff.availability.map((day) => (
                <span
                  key={day}
                  className="px-3 py-1 rounded-full bg-green-100 text-green-700 text-sm font-medium"
                >
                  {day}
                </span>
              ))}
              {staff.availability.length === 0 && (
                <span className="text-gray-400 text-sm italic">No days selected</span>
              )}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}