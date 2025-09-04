"use client";

import { useState } from "react";

export default function StaffPortal() {
  const [selectedDates, setSelectedDates] = useState<number[]>([]);

  // Generate days of the current month
  const today = new Date();
  const year = today.getFullYear();
  const month = today.getMonth();
  const daysInMonth = new Date(year, month + 1, 0).getDate();

  const toggleDate = (day: number) => {
    if (selectedDates.includes(day)) {
      setSelectedDates(selectedDates.filter((d) => d !== day));
    } else {
      setSelectedDates([...selectedDates, day]);
    }
  };

  const handleSave = () => {
    alert(`You selected: ${selectedDates.join(", ")}`);
    console.log("Selected Dates:", selectedDates);
  };

  return (
    <div className="min-h-screen bg-gradient-to-b from-green-50 to-white text-gray-900 p-8">
      {/* Header */}
      <header className="mb-8">
        <h1 className="text-3xl font-bold text-green-700">Staff Portal</h1>
        <p className="text-gray-600">Select the dates you’re available to work.</p>
      </header>

      {/* Calendar */}
      <div className="max-w-2xl mx-auto bg-white rounded-2xl shadow-lg p-6">
        <h2 className="text-xl font-semibold text-center mb-6">
          {today.toLocaleString("default", { month: "long" })} {year}
        </h2>
        <div className="grid grid-cols-7 gap-3 text-center">
          {/* Weekday Headers */}
          {["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"].map((day) => (
            <div key={day} className="text-sm font-medium text-gray-500">
              {day}
            </div>
          ))}

          {/* Empty slots for first day of the month */}
          {Array.from({ length: new Date(year, month, 1).getDay() }).map((_, i) => (
            <div key={`empty-${i}`} />
          ))}

          {/* Days of the month */}
          {Array.from({ length: daysInMonth }, (_, i) => i + 1).map((day) => (
            <button
              key={day}
              onClick={() => toggleDate(day)}
              className={`w-10 h-10 flex items-center justify-center rounded-full transition 
                ${
                  selectedDates.includes(day)
                    ? "bg-green-600 text-white font-bold"
                    : "bg-gray-100 hover:bg-green-100"
                }`}
            >
              {day}
            </button>
          ))}
        </div>

        {/* Save button */}
        <div className="mt-8 text-center">
          <button
            onClick={handleSave}
            className="px-6 py-3 rounded-full bg-green-700 text-white font-medium hover:bg-green-800 transition"
          >
            Save Availability
          </button>
        </div>
      </div>
    </div>
  );
}