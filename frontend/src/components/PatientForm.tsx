// import { useState } from "react";
// import { predictDisease } from "../services/api";
// type FormData = {
//   age: string;
//   gender: string;
//   height_cm: string;
//   weight_kg: string;
//   bmi: string;

//   smoking: string;
//   alcohol: string;
//   family_history: string;

//   temperature: string;
//   heart_rate: string;
//   blood_pressure: string;
//   oxygen_level: string;

//   fever: number;
//   cough: number;
//   fatigue: number;
//   headache: number;
//   body_pain: number;
//   sore_throat: number;
//   runny_nose: number;
//   shortness_of_breath: number;
//   chest_pain: number;
//   nausea: number;
//   vomiting: number;
//   diarrhea: number;
//   abdominal_pain: number;
//   chills: number;
//   sweating: number;
//   skin_rash: number;
//   loss_of_appetite: number;
//   dizziness: number;

//   severity: string;
//   hospitalization: string;
// };

// const initialFormData: FormData = {
//   age: "",
//   gender: "Male",
//   height_cm: "",
//   weight_kg: "",
//   bmi: "",

//   smoking: "No",
//   alcohol: "No",
//   family_history: "No",

//   temperature: "",
//   heart_rate: "",
//   blood_pressure: "Normal",
//   oxygen_level: "",

//   fever: 0,
//   cough: 0,
//   fatigue: 0,
//   headache: 0,
//   body_pain: 0,
//   sore_throat: 0,
//   runny_nose: 0,
//   shortness_of_breath: 0,
//   chest_pain: 0,
//   nausea: 0,
//   vomiting: 0,
//   diarrhea: 0,
//   abdominal_pain: 0,
//   chills: 0,
//   sweating: 0,
//   skin_rash: 0,
//   loss_of_appetite: 0,
//   dizziness: 0,

//   severity: "Mild",
//   hospitalization: "No",
// };

// function PatientForm() {
//   const [formData, setFormData] = useState<FormData>(initialFormData);

//   const [prediction, setPrediction] = useState<{
//   predicted_disease: string;
//   confidence: number;
// } | null>(null);
//   const [loading, setLoading] = useState(false);
//   const [error, setError] = useState("");


//   const handleChange = (
//     e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>
//   ) => {
//     const { name, value } = e.target;

//     setFormData((previous) => ({
//       ...previous,
//       [name]: value,
//     }));
//   };

//   const handleSymptomChange = (name: keyof FormData) => {
//     setFormData((previous) => ({
//       ...previous,
//       [name]: previous[name] === 1 ? 0 : 1,
//     }));
//   };

//   const calculateBMI = () => {
//     const height = Number(formData.height_cm);
//     const weight = Number(formData.weight_kg);

//     if (height > 0 && weight > 0) {
//       const heightInMeters = height / 100;
//       const bmi = weight / (heightInMeters * heightInMeters);

//       setFormData((previous) => ({
//         ...previous,
//         bmi: bmi.toFixed(2),
//       }));
//     }
//   };

// const handleSubmit = async (
//   e: React.FormEvent<HTMLFormElement>
// ) => {
//   e.preventDefault();

//   setLoading(true);
//   setError("");
//   setPrediction(null);
  
//   try {
//     const patientData = {
//       age: Number(formData.age),
//       gender: formData.gender,
//       height_cm: Number(formData.height_cm),
//       weight_kg: Number(formData.weight_kg),
//       bmi: Number(formData.bmi),

//       smoking: formData.smoking,
//       alcohol: formData.alcohol,
//       family_history: formData.family_history,

//       temperature: Number(formData.temperature),
//       heart_rate: Number(formData.heart_rate),
//       blood_pressure: formData.blood_pressure,
//       oxygen_level: Number(formData.oxygen_level),

//       fever: formData.fever,
//       cough: formData.cough,
//       fatigue: formData.fatigue,
//       headache: formData.headache,
//       body_pain: formData.body_pain,
//       sore_throat: formData.sore_throat,
//       runny_nose: formData.runny_nose,
//       shortness_of_breath: formData.shortness_of_breath,
//       chest_pain: formData.chest_pain,
//       nausea: formData.nausea,
//       vomiting: formData.vomiting,
//       diarrhea: formData.diarrhea,
//       abdominal_pain: formData.abdominal_pain,
//       chills: formData.chills,
//       sweating: formData.sweating,
//       skin_rash: formData.skin_rash,
//       loss_of_appetite: formData.loss_of_appetite,
//       dizziness: formData.dizziness,

//       severity: formData.severity,
//       hospitalization: formData.hospitalization,
//     };

//     const result: any = await predictDisease(patientData);

//     setPrediction(result);

//   } catch(error){
//     setError("Prediction failed");
//   } finally {
//     setLoading(false);
//   }


// };
//   const symptoms = [
//     ["fever", "Fever"],
//     ["cough", "Cough"],
//     ["fatigue", "Fatigue"],
//     ["headache", "Headache"],
//     ["body_pain", "Body Pain"],
//     ["sore_throat", "Sore Throat"],
//     ["runny_nose", "Runny Nose"],
//     ["shortness_of_breath", "Shortness of Breath"],
//     ["chest_pain", "Chest Pain"],
//     ["nausea", "Nausea"],
//     ["vomiting", "Vomiting"],
//     ["diarrhea", "Diarrhea"],
//     ["abdominal_pain", "Abdominal Pain"],
//     ["chills", "Chills"],
//     ["sweating", "Sweating"],
//     ["skin_rash", "Skin Rash"],
//     ["loss_of_appetite", "Loss of Appetite"],
//     ["dizziness", "Dizziness"],
//   ] as const;

//   return (
//     <div className="patient-form">
//       <form onSubmit={handleSubmit}>
//         {/* ================= PATIENT INFORMATION ================= */}

//         <section>
//           <h2>👤 Patient Information</h2>

//           <label>Age</label>
//           <input
//             type="number"
//             name="age"
//             value={formData.age}
//             onChange={handleChange}
//             placeholder="Enter age"
//             required
//           />

//           <label>Gender</label>
//           <select
//             name="gender"
//             value={formData.gender}
//             onChange={handleChange}
//           >
//             <option value="Male">Male</option>
//             <option value="Female">Female</option>
//           </select>

//           <label>Height (cm)</label>
//           <input
//             type="number"
//             name="height_cm"
//             value={formData.height_cm}
//             onChange={handleChange}
//             placeholder="e.g. 170"
//             required
//           />

//           <label>Weight (kg)</label>
//           <input
//             type="number"
//             name="weight_kg"
//             value={formData.weight_kg}
//             onChange={handleChange}
//             placeholder="e.g. 70"
//             required
//           />

//           <label>BMI</label>

//           <div>
//             <input
//               type="number"
//               step="0.01"
//               name="bmi"
//               value={formData.bmi}
//               onChange={handleChange}
//               placeholder="Calculated automatically"
//               required
//             />

//             <button type="button" onClick={calculateBMI}>
//               Calculate BMI
//             </button>
//           </div>
//         </section>

//         {/* ================= LIFESTYLE ================= */}

//         <section>
//           <h2>🏃 Lifestyle & History</h2>

//           <label>Smoking</label>
//           <select
//             name="smoking"
//             value={formData.smoking}
//             onChange={handleChange}
//           >
//             <option value="No">No</option>
//             <option value="Yes">Yes</option>
//           </select>

//           <label>Alcohol</label>
//           <select
//             name="alcohol"
//             value={formData.alcohol}
//             onChange={handleChange}
//           >
//             <option value="No">No</option>
//             <option value="Yes">Yes</option>
//           </select>

//           <label>Family History</label>
//           <select
//             name="family_history"
//             value={formData.family_history}
//             onChange={handleChange}
//           >
//             <option value="No">No</option>
//             <option value="Yes">Yes</option>
//           </select>
//         </section>

//         {/* ================= VITAL SIGNS ================= */}

//         <section>
//           <h2>❤️ Vital Signs</h2>

//           <label>Temperature (°F)</label>
//           <input
//             type="number"
//             step="0.1"
//             name="temperature"
//             value={formData.temperature}
//             onChange={handleChange}
//             placeholder="e.g. 98.6"
//             required
//           />

//           <label>Heart Rate</label>
//           <input
//             type="number"
//             name="heart_rate"
//             value={formData.heart_rate}
//             onChange={handleChange}
//             placeholder="Beats per minute"
//             required
//           />

//           <label>Blood Pressure</label>
//           <select
//             name="blood_pressure"
//             value={formData.blood_pressure}
//             onChange={handleChange}
//           >
//             <option value="Normal">Normal</option>
//             <option value="Elevated">Elevated</option>
//             <option value="High">High</option>
//             <option value="Low">Low</option>
//           </select>

//           <label>Oxygen Level (%)</label>
//           <input
//             type="number"
//             name="oxygen_level"
//             value={formData.oxygen_level}
//             onChange={handleChange}
//             placeholder="e.g. 98"
//             required
//           />
//         </section>

//         {/* ================= SYMPTOMS ================= */}

//         <section>
//           <h2>🤒 Symptoms</h2>

//           <div className="symptoms-grid">
//             {symptoms.map(([name, label]) => (
//               <label key={name}>
//                 <input
//                   type="checkbox"
//                   checked={formData[name] === 1}
//                   onChange={() =>
//                     handleSymptomChange(name as keyof FormData)
//                   }
//                 />

//                 {label}
//               </label>
//             ))}
//           </div>
//         </section>

//         {/* ================= MEDICAL STATUS ================= */}

//         <section>
//           <h2>🏥 Medical Status</h2>

//           <label>Severity</label>
//           <select
//             name="severity"
//             value={formData.severity}
//             onChange={handleChange}
//           >
//             <option value="Mild">Mild</option>
//             <option value="Moderate">Moderate</option>
//             <option value="Severe">Severe</option>
//           </select>

//           <label>Hospitalization</label>
//           <select
//             name="hospitalization"
//             value={formData.hospitalization}
//             onChange={handleChange}
//           >
//             <option value="No">No</option>
//             <option value="Yes">Yes</option>
//           </select>
//         </section>

//         {/* ================= SUBMIT ================= */}

//         <button type="submit" disabled={loading}>
//           {loading ? "⏳ Predicting..." : "🩺 Predict Disease"}
//         </button>
//         <button
//           type="button"
//           onClick={() => {
//             setFormData(initialFormData);
//             setPrediction(null);
//             setError("");
//         }}
//       >
//         🔄 Reset
//         </button>

//       </form>

//       {error && (
//         <div className="error-card">
//           {error}
//         </div>
//       )}

//         {prediction && (
//   <div className="result-card">
//     <h2>🩺 Prediction Result</h2>

//     <h3>{prediction.predicted_disease}</h3>

//     <p>
//       <strong>Confidence:</strong>{" "}
//       {prediction.confidence}%
//     </p>
//   </div>
// )}

// </div>
// );
// }

// export default PatientForm;


import { useState } from "react";
import { predictDisease } from "../services/api";

type FormData = {
  age: string;
  gender: string;
  height_cm: string;
  weight_kg: string;
  bmi: string;
  smoking: string;
  alcohol: string;
  family_history: string;
  temperature: string;
  heart_rate: string;
  blood_pressure: string;
  oxygen_level: string;
  fever: number;
  cough: number;
  fatigue: number;
  headache: number;
  body_pain: number;
  sore_throat: number;
  runny_nose: number;
  shortness_of_breath: number;
  chest_pain: number;
  nausea: number;
  vomiting: number;
  diarrhea: number;
  abdominal_pain: number;
  chills: number;
  sweating: number;
  skin_rash: number;
  loss_of_appetite: number;
  dizziness: number;
  severity: string;
  hospitalization: string;
};

const initialFormData: FormData = {
  age: "",
  gender: "Male",
  height_cm: "",
  weight_kg: "",
  bmi: "",
  smoking: "No",
  alcohol: "No",
  family_history: "No",
  temperature: "",
  heart_rate: "",
  blood_pressure: "Normal",
  oxygen_level: "",
  fever: 0,
  cough: 0,
  fatigue: 0,
  headache: 0,
  body_pain: 0,
  sore_throat: 0,
  runny_nose: 0,
  shortness_of_breath: 0,
  chest_pain: 0,
  nausea: 0,
  vomiting: 0,
  diarrhea: 0,
  abdominal_pain: 0,
  chills: 0,
  sweating: 0,
  skin_rash: 0,
  loss_of_appetite: 0,
  dizziness: 0,
  severity: "Mild",
  hospitalization: "No",
};

// Define the prediction response type
type PredictionResponse = {
  predicted_disease: string;
  confidence: number;
};

function PatientForm() {
  const [formData, setFormData] = useState<FormData>(initialFormData);
  const [prediction, setPrediction] = useState<PredictionResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleChange = (
    e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>
  ) => {
    const { name, value } = e.target;
    setFormData((previous) => ({
      ...previous,
      [name]: value,
    }));
  };

  const handleSymptomChange = (name: keyof FormData) => {
    setFormData((previous) => ({
      ...previous,
      [name]: previous[name] === 1 ? 0 : 1,
    }));
  };

  const calculateBMI = () => {
    const height = Number(formData.height_cm);
    const weight = Number(formData.weight_kg);

    if (height > 0 && weight > 0) {
      const heightInMeters = height / 100;
      const bmi = weight / (heightInMeters * heightInMeters);
      setFormData((previous) => ({
        ...previous,
        bmi: bmi.toFixed(2),
      }));
    } else {
      setError("Please enter valid height and weight values");
      setTimeout(() => setError(""), 3000);
    }
  };

  const validateForm = (): boolean => {
    // Check required fields
    const requiredFields = [
      'age', 'height_cm', 'weight_kg', 'temperature', 
      'heart_rate', 'oxygen_level'
    ];
    
    for (const field of requiredFields) {
      if (!formData[field as keyof FormData]) {
        setError(`Please fill in the ${field.replace('_', ' ')} field`);
        return false;
      }
    }

    // Validate numeric values
    const age = Number(formData.age);
    const height = Number(formData.height_cm);
    const weight = Number(formData.weight_kg);
    const temperature = Number(formData.temperature);
    const heartRate = Number(formData.heart_rate);
    const oxygenLevel = Number(formData.oxygen_level);

    if (age < 0 || age > 120) {
      setError("Please enter a valid age (0-120)");
      return false;
    }

    if (height < 50 || height > 300) {
      setError("Please enter a valid height (50-300 cm)");
      return false;
    }

    if (weight < 10 || weight > 500) {
      setError("Please enter a valid weight (10-500 kg)");
      return false;
    }

    if (temperature < 90 || temperature > 110) {
      setError("Please enter a valid temperature (90-110 °F)");
      return false;
    }

    if (heartRate < 30 || heartRate > 200) {
      setError("Please enter a valid heart rate (30-200 bpm)");
      return false;
    }

    if (oxygenLevel < 50 || oxygenLevel > 100) {
      setError("Please enter a valid oxygen level (50-100%)");
      return false;
    }

    return true;
  };

  const handleSubmit = async (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    
    // Clear previous results
    setError("");
    setPrediction(null);

    // Validate form
    if (!validateForm()) {
      return;
    }

    setLoading(true);

    try {
      const patientData = {
        age: Number(formData.age),
        gender: formData.gender,
        height_cm: Number(formData.height_cm),
        weight_kg: Number(formData.weight_kg),
        bmi: Number(formData.bmi) || 0,
        smoking: formData.smoking,
        alcohol: formData.alcohol,
        family_history: formData.family_history,
        temperature: Number(formData.temperature),
        heart_rate: Number(formData.heart_rate),
        blood_pressure: formData.blood_pressure,
        oxygen_level: Number(formData.oxygen_level),
        fever: formData.fever,
        cough: formData.cough,
        fatigue: formData.fatigue,
        headache: formData.headache,
        body_pain: formData.body_pain,
        sore_throat: formData.sore_throat,
        runny_nose: formData.runny_nose,
        shortness_of_breath: formData.shortness_of_breath,
        chest_pain: formData.chest_pain,
        nausea: formData.nausea,
        vomiting: formData.vomiting,
        diarrhea: formData.diarrhea,
        abdominal_pain: formData.abdominal_pain,
        chills: formData.chills,
        sweating: formData.sweating,
        skin_rash: formData.skin_rash,
        loss_of_appetite: formData.loss_of_appetite,
        dizziness: formData.dizziness,
        severity: formData.severity,
        hospitalization: formData.hospitalization,
      };

      const result = await predictDisease(patientData);
      
      // Check if result has the expected structure
      if (result && typeof result === 'object') {
        setPrediction(result);
      } else {
        throw new Error("Invalid response format");
      }
    } catch (error) {
      console.error("Prediction error:", error);
      setError(
        error instanceof Error 
          ? error.message 
          : "Prediction failed. Please try again."
      );
    } finally {
      setLoading(false);
    }
  };

  const handleReset = () => {
    setFormData(initialFormData);
    setPrediction(null);
    setError("");
  };

  const symptoms = [
    ["fever", "Fever"],
    ["cough", "Cough"],
    ["fatigue", "Fatigue"],
    ["headache", "Headache"],
    ["body_pain", "Body Pain"],
    ["sore_throat", "Sore Throat"],
    ["runny_nose", "Runny Nose"],
    ["shortness_of_breath", "Shortness of Breath"],
    ["chest_pain", "Chest Pain"],
    ["nausea", "Nausea"],
    ["vomiting", "Vomiting"],
    ["diarrhea", "Diarrhea"],
    ["abdominal_pain", "Abdominal Pain"],
    ["chills", "Chills"],
    ["sweating", "Sweating"],
    ["skin_rash", "Skin Rash"],
    ["loss_of_appetite", "Loss of Appetite"],
    ["dizziness", "Dizziness"],
  ] as const;

  return (
    <div className="patient-form">
      <form onSubmit={handleSubmit}>
        {/* ================= PATIENT INFORMATION ================= */}
        <section>
          <h2>👤 Patient Information</h2>

          <div className="form-group">
            <label>Age</label>
            <input
              type="number"
              name="age"
              value={formData.age}
              onChange={handleChange}
              placeholder="Enter age"
              min="0"
              max="120"
              required
            />
          </div>

          <div className="form-group">
            <label>Gender</label>
            <select
              name="gender"
              value={formData.gender}
              onChange={handleChange}
            >
              <option value="Male">Male</option>
              <option value="Female">Female</option>
              <option value="Other">Other</option>
            </select>
          </div>

          <div className="form-group">
            <label>Height (cm)</label>
            <input
              type="number"
              name="height_cm"
              value={formData.height_cm}
              onChange={handleChange}
              placeholder="e.g. 170"
              min="50"
              max="300"
              required
            />
          </div>

          <div className="form-group">
            <label>Weight (kg)</label>
            <input
              type="number"
              name="weight_kg"
              value={formData.weight_kg}
              onChange={handleChange}
              placeholder="e.g. 70"
              min="10"
              max="500"
              required
            />
          </div>

          <div className="form-group">
            <label>BMI</label>
            <div className="bmi-container">
              <input
                type="number"
                step="0.01"
                name="bmi"
                value={formData.bmi}
                onChange={handleChange}
                placeholder="Calculated automatically"
                readOnly
              />
              <button type="button" onClick={calculateBMI} className="bmi-btn">
                Calculate BMI
              </button>
            </div>
          </div>
        </section>

        {/* ================= LIFESTYLE ================= */}
        <section>
          <h2>🏃 Lifestyle & History</h2>

          <div className="form-group">
            <label>Smoking</label>
            <select
              name="smoking"
              value={formData.smoking}
              onChange={handleChange}
            >
              <option value="No">No</option>
              <option value="Yes">Yes</option>
            </select>
          </div>

          <div className="form-group">
            <label>Alcohol</label>
            <select
              name="alcohol"
              value={formData.alcohol}
              onChange={handleChange}
            >
              <option value="No">No</option>
              <option value="Yes">Yes</option>
            </select>
          </div>

          <div className="form-group">
            <label>Family History</label>
            <select
              name="family_history"
              value={formData.family_history}
              onChange={handleChange}
            >
              <option value="No">No</option>
              <option value="Yes">Yes</option>
            </select>
          </div>
        </section>

        {/* ================= VITAL SIGNS ================= */}
        <section>
          <h2>❤️ Vital Signs</h2>

          <div className="form-group">
            <label>Temperature (°F)</label>
            <input
              type="number"
              step="0.1"
              name="temperature"
              value={formData.temperature}
              onChange={handleChange}
              placeholder="e.g. 98.6"
              min="90"
              max="110"
              required
            />
          </div>

          <div className="form-group">
            <label>Heart Rate (bpm)</label>
            <input
              type="number"
              name="heart_rate"
              value={formData.heart_rate}
              onChange={handleChange}
              placeholder="Beats per minute"
              min="30"
              max="200"
              required
            />
          </div>

          <div className="form-group">
            <label>Blood Pressure</label>
            <select
              name="blood_pressure"
              value={formData.blood_pressure}
              onChange={handleChange}
            >
              <option value="Normal">Normal</option>
              <option value="Elevated">Elevated</option>
              <option value="High">High</option>
              <option value="Low">Low</option>
            </select>
          </div>

          <div className="form-group">
            <label>Oxygen Level (%)</label>
            <input
              type="number"
              name="oxygen_level"
              value={formData.oxygen_level}
              onChange={handleChange}
              placeholder="e.g. 98"
              min="50"
              max="100"
              required
            />
          </div>
        </section>

        {/* ================= SYMPTOMS ================= */}
        <section>
          <h2>🤒 Symptoms</h2>
          <p className="symptom-hint">Click on symptoms that apply</p>
          <div className="symptoms-grid">
            {symptoms.map(([name, label]) => (
              <label key={name} className="symptom-item">
                <input
                  type="checkbox"
                  checked={formData[name] === 1}
                  onChange={() => handleSymptomChange(name as keyof FormData)}
                />
                {label}
              </label>
            ))}
          </div>
        </section>

        {/* ================= MEDICAL STATUS ================= */}
        <section>
          <h2>🏥 Medical Status</h2>

          <div className="form-group">
            <label>Severity</label>
            <select
              name="severity"
              value={formData.severity}
              onChange={handleChange}
            >
              <option value="Mild">Mild</option>
              <option value="Moderate">Moderate</option>
              <option value="Severe">Severe</option>
            </select>
          </div>

          <div className="form-group">
            <label>Hospitalization</label>
            <select
              name="hospitalization"
              value={formData.hospitalization}
              onChange={handleChange}
            >
              <option value="No">No</option>
              <option value="Yes">Yes</option>
            </select>
          </div>
        </section>

        {/* ================= BUTTONS ================= */}
        <div className="button-group">
          <button type="submit" disabled={loading} className="predict-btn">
            {loading ? "⏳ Predicting..." : "🩺 Predict Disease"}
          </button>
          <button type="button" onClick={handleReset} className="reset-btn">
            🔄 Reset
          </button>
        </div>
      </form>

      {error && (
        <div className="error-card">
          <span className="error-icon">❌</span>
          {error}
        </div>
      )}

      {prediction && (
        <div className="result-card">
          <h2>🩺 Prediction Result</h2>
          <div className="result-disease">
            <h3>{prediction.predicted_disease}</h3>
          </div>
          <p>
            <strong>Confidence:</strong>{" "}
            <span className="confidence-score">
              {(prediction.confidence * 100).toFixed(1)}%
            </span>
          </p>
          <div className="confidence-bar">
            <div 
              className="confidence-fill" 
              style={{ width: `${Math.min(prediction.confidence * 100, 100)}%` }}
            />
          </div>
        </div>
      )}
    </div>
  );
}

export default PatientForm;