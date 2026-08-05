// const API_BASE_URL = "http://127.0.0.1:8000";

// export interface PredictionResponse {
//   predicted_disease: string;
//   confidence: number;
// }

// export const predictDisease = async (
//   patientData: Record<string, string | number>
// ): Promise<PredictionResponse> => {
//   const response = await fetch(`${API_BASE_URL}/predict`, {
//     method: "POST",
//     headers: {
//       "Content-Type": "application/json",
//     },
//     body: JSON.stringify(patientData),
//   });

//   if (!response.ok) {
//     throw new Error("Prediction request failed");
//   }

//   const data: PredictionResponse = await response.json();

//   return data;
// };






// const API_URL = 'http://localhost:8000';
const API_URL =
  import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

export const predictDisease = async (data: any) => {
  const response = await fetch(`${API_URL}/predict`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(data),
  });
  
  if (!response.ok) {
    throw new Error(`HTTP error! status: ${response.status}`);
  }
  
  return response.json();
};

export const checkHealth = async () => {
  const response = await fetch(`${API_URL}/health`);
  return response.json();
};



