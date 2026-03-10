# AUTO VIDEO GENERATOR

**Assignment Report: Brief Explanations of Decisions Made**  
**Date:** 10 March 2026

## 1. Assignment Prompt Interpreted

This report explains the key decisions made while building the Auto Video Generator assignment and the practical reasoning behind each choice.

The main objective was to deliver an end-to-end script-to-video pipeline that is easy to run, easy to modify, and visually polished enough for presentation use.

## 2. Working Approach and Priorities

Before implementation, I prioritized three factors: reliability, clarity of structure, and output quality.

- **Reliability:** The project should run with minimal setup friction.
- **Clarity:** Each module should have one clear responsibility.
- **Output quality:** Scenes should feel smooth and intentional, not static or abrupt.

## 3. Key Decisions and Brief Explanations

1. **One line per scene in `input/input.txt`:**  
   This format is easy for non-technical editing and gives direct control over narration pace.

2. **Use gTTS for speech generation:**  
   It provides fast, lightweight text-to-speech with minimal setup, which fits a starter assignment.  
   Tradeoff accepted: internet dependency and less voice customization.

3. **Keep processing steps modular (`text_parser`, `tts_generator`, `slide_generator`, `video_builder`):**  
   This separation reduces debugging time and allows independent improvements without rewriting the full pipeline.

4. **Move visual and timing parameters to `config/settings.py`:**  
   Centralizing settings improves maintainability and enables faster experimentation with style, resolution, and transitions.

5. **Upgrade slide design from plain backgrounds to layered visuals:**  
   Added gradient themes, glow, blobs, panel styling, grain, and vignette.  
   This improved perceived production quality while preserving text readability.

6. **Replace blink-like transitions with overlap crossfades plus gentle zoom motion:**  
   Earlier hard fades felt cut off. Crossfades produce continuous flow and a better narrative rhythm.

7. **Add defensive handling for scene mismatches and resource cleanup:**  
   If slide/audio counts differ, the pipeline still renders valid scenes and closes clips properly to avoid file-lock or memory issues.

## 4. Alternatives Considered and Why They Were Not Chosen

- **Single monolithic script:** Faster initially, but rejected because future edits become harder and more error-prone.
- **Static transitions only:** Created a slideshow feel and less professional pacing.
- **Manual template-based slide design:** Less scalable than procedural generation for repeated use.

## 5. Outcome

The final solution converts plain text into a narrated video with improved visual quality and streamlined scene transitions.

The codebase now supports straightforward customization and clearer maintainability, which aligns with the assignment objective of thoughtful, explainable decision-making.

**Prepared by:** Project Author
