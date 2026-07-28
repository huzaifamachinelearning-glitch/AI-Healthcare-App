import { useState } from "react";

function PatientForm() {
  const [age, setAge] = useState("");
  const [gender, setGender] = useState("Male");
  const [height, setHeight] = useState("");
  const [weight, setWeight] = useState("");
  const [temperature, setTemperature] = useState("");
  const [heartRate, setHeartRate] = useState("");
  const [oxygenLevel, setOxygenLevel] = useState("");

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();

    console.log({
      age,
      gender,
      height_cm: height,
      weight_kg: weight,
      temperature,
      heart_rate: heartRate,
      oxygen_level: oxygenLevel,
    });
  };

  return (
    <div className="patient-form">
      <h2>Patient Information</h2>

      <form onSubmit={handleSubmit}>

        <label>Age</label>
        <input
          type="number"
          value={age}
          onChange={(e) => setAge(e.target.value)}
          placeholder="Enter age"
        />

        <label>Gender</label>
        <select
          value={gender}
          onChange={(e) => setGender(e.target.value)}
        >
          <option value="Male">Male</option>
          <option value="Female">Female</option>
        </select>

        <label>Height (cm)</label>
        <input
          type="number"
          value={height}
          onChange={(e) => setHeight(e.target.value)}
          placeholder="Enter height"
        />

        <label>Weight (kg)</label>
        <input
          type="number"
          value={weight}
          onChange={(e) => setWeight(e.target.value)}
          placeholder="Enter weight"
        />

        <label>Temperature</label>
        <input
          type="number"
          step="0.1"
          value={temperature}
          onChange={(e) => setTemperature(e.target.value)}
          placeholder="e.g. 98.6"
        />

        <label>Heart Rate</label>
        <input
          type="number"
          value={heartRate}
          onChange={(e) => setHeartRate(e.target.value)}
          placeholder="Beats per minute"
        />

        <label>Oxygen Level (%)</label>
        <input
          type="number"
          value={oxygenLevel}
          onChange={(e) => setOxygenLevel(e.target.value)}
          placeholder="e.g. 98"
        />

        <h3>Symptoms</h3>

<div className="symptoms-grid">

  {[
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
  ].map(([name, label]) => (
    <label key={name}>
      <input type="checkbox" />
      {label}
    </label>
  ))}

</div>

        <button type="submit">
          Continue →
        </button>

      </form>
    </div>
  );
}

export default PatientForm;