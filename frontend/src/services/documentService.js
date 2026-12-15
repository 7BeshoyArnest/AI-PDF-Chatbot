
import axios from "axios";

const api = axios.create({
  baseURL: "/api",
});

export const uploadPDF = async (file) => {
  const formData = new FormData();

  formData.append("file", file);

  const response = await api.post("/documents/upload", formData);

  return response.data;
};
