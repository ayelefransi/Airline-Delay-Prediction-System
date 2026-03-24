import { useState } from 'react';
import validOptions from './options.json';

function App() {
  const [formData, setFormData] = useState({
    AIRLINE: validOptions.Airline[0] || '',
    ORIGIN_AIRPORT: validOptions.Origin[0] || '',
    DESTINATION_AIRPORT: validOptions.Dest[0] || '',
    DAY_OF_WEEK: 1,
    DISTANCE: '',
    DEPARTURE_DELAY: ''
  });
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: value
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setResult(null);
    setError(null);

    const payload = {
      AIRLINE: formData.AIRLINE,
      ORIGIN_AIRPORT: formData.ORIGIN_AIRPORT,
      DESTINATION_AIRPORT: formData.DESTINATION_AIRPORT,
      DAY_OF_WEEK: parseInt(formData.DAY_OF_WEEK, 10),
      DISTANCE: parseFloat(formData.DISTANCE),
      DEPARTURE_DELAY: parseFloat(formData.DEPARTURE_DELAY)
    };

    try {
      // Assuming FastAPI is running on port 8000
      const response = await fetch('http://localhost:8000/predict', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      });

      const data = await response.json();

      if (!response.ok || data.error) {
        throw new Error(data.error || 'Server responded with an error');
      }

      setResult(data.prediction);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen text-slate-800 flex items-center justify-center p-4">
      <div className="w-full max-w-2xl bg-white shadow-xl shadow-slate-200/50 rounded-2xl p-6 sm:p-10 border border-slate-100 transition-all">
        
        {/* Header */}
        <div className="mb-8 text-center space-y-3">
          <div className="inline-flex items-center justify-center w-16 h-16 rounded-2xl bg-indigo-50 text-indigo-600 mb-2 ring-1 ring-inset ring-indigo-100">
            <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" strokeWidth="1.5" stroke="currentColor" className="w-8 h-8">
              <path strokeLinecap="round" strokeLinejoin="round" d="M6 12L3.269 3.125A59.769 59.769 0 0121.485 12 59.768 59.768 0 013.27 20.875L5.999 12Zm0 0h7.5" />
            </svg>
          </div>
          <h1 className="text-3xl font-bold text-slate-900 tracking-tight">Flight Arrival Delay Predictor</h1>
          <p className="text-slate-500 font-medium text-sm sm:text-base">Enter the flight details below to predict the estimated arrival delay using our machine learning model.</p>
        </div>

        {/* Form */}
        <form onSubmit={handleSubmit} className="space-y-6">
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-6">
            <div className="space-y-2">
              <label htmlFor="AIRLINE" className="block text-sm font-semibold text-slate-700">Airline Code</label>
              <select id="AIRLINE" name="AIRLINE" value={formData.AIRLINE} onChange={handleChange} required className="w-full px-4 py-2.5 bg-slate-50 border border-slate-200 rounded-lg text-slate-900 focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all font-medium cursor-pointer">
                {validOptions.Airline.map(option => (
                  <option key={option} value={option}>{option}</option>
                ))}
              </select>
            </div>

            <div className="space-y-2">
              <label htmlFor="DAY_OF_WEEK" className="block text-sm font-semibold text-slate-700">Day of Week (1-7)</label>
              <input type="number" id="DAY_OF_WEEK" name="DAY_OF_WEEK" min="1" max="7" value={formData.DAY_OF_WEEK} onChange={handleChange} required className="w-full px-4 py-2.5 bg-slate-50 border border-slate-200 rounded-lg text-slate-900 focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all font-medium"/>
            </div>

            <div className="space-y-2">
              <label htmlFor="ORIGIN_AIRPORT" className="block text-sm font-semibold text-slate-700">Origin Airport (IATA)</label>
              <select id="ORIGIN_AIRPORT" name="ORIGIN_AIRPORT" value={formData.ORIGIN_AIRPORT} onChange={handleChange} required className="w-full px-4 py-2.5 bg-slate-50 border border-slate-200 rounded-lg text-slate-900 focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all font-medium cursor-pointer">
                {validOptions.Origin.map(option => (
                  <option key={option} value={option}>{option}</option>
                ))}
              </select>
            </div>

            <div className="space-y-2">
              <label htmlFor="DESTINATION_AIRPORT" className="block text-sm font-semibold text-slate-700">Destination Airport (IATA)</label>
              <select id="DESTINATION_AIRPORT" name="DESTINATION_AIRPORT" value={formData.DESTINATION_AIRPORT} onChange={handleChange} required className="w-full px-4 py-2.5 bg-slate-50 border border-slate-200 rounded-lg text-slate-900 focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all font-medium cursor-pointer">
                {validOptions.Dest.map(option => (
                  <option key={option} value={option}>{option}</option>
                ))}
              </select>
            </div>

            <div className="space-y-2">
              <label htmlFor="DISTANCE" className="block text-sm font-semibold text-slate-700">Distance (Miles)</label>
              <input type="number" id="DISTANCE" name="DISTANCE" min="0" step="any" value={formData.DISTANCE} onChange={handleChange} placeholder="e.g., 500" required className="w-full px-4 py-2.5 bg-slate-50 border border-slate-200 rounded-lg text-slate-900 focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all placeholder-slate-400 font-medium"/>
            </div>

            <div className="space-y-2">
              <label htmlFor="DEPARTURE_DELAY" className="block text-sm font-semibold text-slate-700">Departure Delay (Minutes)</label>
              <input type="number" id="DEPARTURE_DELAY" name="DEPARTURE_DELAY" step="any" value={formData.DEPARTURE_DELAY} onChange={handleChange} placeholder="e.g., 15 (can be negative)" required className="w-full px-4 py-2.5 bg-slate-50 border border-slate-200 rounded-lg text-slate-900 focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all placeholder-slate-400 font-medium"/>
            </div>
          </div>

          <button type="submit" disabled={loading} className={`w-full mt-4 bg-indigo-600 hover:bg-indigo-700 text-white font-semibold py-3 px-4 rounded-xl shadow-lg shadow-indigo-200 focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:ring-offset-2 transition-all flex justify-center items-center ${loading ? 'opacity-80 cursor-not-allowed' : ''}`}>
            <span>{loading ? 'Predicting...' : 'Predict Delay'}</span>
            {loading && (
              <svg className="animate-spin ml-2 h-5 w-5" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
              </svg>
            )}
          </button>
        </form>

        {/* Result Area */}
        {result !== null && !error && (
          <div className="mt-8 transition-all duration-500 ease-out transform scale-100 opacity-100">
            {result <= 0 ? (
              <div className="p-6 rounded-xl border flex items-center space-x-4 bg-emerald-50 border-emerald-200 text-emerald-800">
                <div className="flex-shrink-0">
                  <svg xmlns="http://www.w3.org/2000/svg" className="h-10 w-10 text-emerald-500" fill="none" viewBox="0 0 24 24" stroke="currentColor" strokeWidth="2">
                    <path strokeLinecap="round" strokeLinejoin="round" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                  </svg>
                </div>
                <div>
                  <h3 className="text-lg font-bold">On Time / Early</h3>
                  <p className="text-sm mt-1 font-medium">The model predicts an arrival delay of {result.toFixed(2)} minutes, meaning the flight should arrive on time or early.</p>
                </div>
              </div>
            ) : (
               <div className="p-6 rounded-xl border flex items-center space-x-4 bg-rose-50 border-rose-200 text-rose-800">
                 <div className="flex-shrink-0">
                   <svg xmlns="http://www.w3.org/2000/svg" className="h-10 w-10 text-rose-500" fill="none" viewBox="0 0 24 24" stroke="currentColor" strokeWidth="2">
                     <path strokeLinecap="round" strokeLinejoin="round" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
                   </svg>
                 </div>
                 <div>
                   <h3 className="text-lg font-bold">Delayed</h3>
                   <p className="text-sm mt-1 font-medium">Warning: Delayed by approximately {result.toFixed(2)} minutes.</p>
                 </div>
               </div>
            )}
          </div>
        )}

        {error && (
          <div className="mt-8 transition-all duration-500 ease-out">
            <div className="p-6 rounded-xl border flex items-center space-x-4 bg-slate-100 border-slate-300 text-slate-700">
              <div className="flex-shrink-0">
                <svg xmlns="http://www.w3.org/2000/svg" className="h-10 w-10 text-slate-500" fill="none" viewBox="0 0 24 24" stroke="currentColor" strokeWidth="2">
                  <path strokeLinecap="round" strokeLinejoin="round" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
                </svg>
              </div>
              <div>
                <h3 className="text-lg font-bold">Error Occurred</h3>
                <p className="text-sm mt-1 font-medium">{error}</p>
              </div>
            </div>
          </div>
        )}

      </div>
    </div>
  );
}

export default App;
