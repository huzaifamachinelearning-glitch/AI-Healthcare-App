import axios from "axios";

const API = axios.create({
  baseURL: "http://127.0.0.1:8000",
  headers: {
    "Content-Type": "application/json",
  },
});

export const predictDisease = async (patientData) => {
  const response = await API.post("/predict", patientData);
  return response.data;
};