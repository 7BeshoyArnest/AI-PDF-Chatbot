import axios from "axios";

const api = axios.create({
  baseURL: "/api",
  headers: {
    "Content-Type": "application/json",
  },
});

export const sendMessage = async (question, conversationHistory = "") => {
  const response = await api.post("/chat/", {
    question,
    conversation_history: conversationHistory,
  });

  return response.data;
};