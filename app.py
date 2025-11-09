// src/App.jsx
import React, { useEffect, useState, useRef } from "react";

/*
  Prototype Flashcards
  - Coller dans src/App.jsx d'un projet React (Vite / CRA)
  - Optionnel : installer tesseract.js pour OCR (npm i tesseract.js)
  - Fonctionne sans backend (localStorage)
*/

function App() {
  const [cards, setCards] = useState(() => {
    try {
      return JSON.parse(localStorage.getItem("flashcards_v1") || "[]");
    } catch {
      return [];
    }
  });
  const [currentIdx, setCurrentIdx] = useState(0);
  const [showAnswer, setShowAnswer] = useState(false);
  const [goal, setGoal] = useState(() => Number(localStorage.getItem("goal_score")) || 15);
  const [listening, setListening] = useState(false);

  const recRef = useRef(null);
  const workerRef = useRef(null);
  const canvasRef = useRef(null);
  const drawing = useRef(false);

  useEffect(() => {
    localStorage.setItem("flashcards_v1", JSON.stringify(cards));
  }, [cards]);

  useEffect(() => {
    localStorage.setItem("goal_score", String(goal));
  }, [goal]);

  // --- Card ops ---
  function addCard(q, a) {
    const c
