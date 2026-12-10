
import axios from "axios";

const API = axios.create({
  baseURL: "http://127.0.0.1:8000",
});

export const uploadDocument = async (file) => {
  const formData = new FormData();
  formData.append("file", file);

  const response = await API.post("/upload", formData);

  return response.data;
};

export const sendMessage = async (question, conversationId) => {
  const response = await API.post("/chat", {
    question,
    conversation_id: conversationId,
  });

  return response.data;
};
