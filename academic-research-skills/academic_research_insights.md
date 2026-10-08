# Academic Research Skills: Insights & Application

Based on an analysis of the `Imbad0202/academic-research-skills` repository, here is a breakdown of how the suite builds a research paper, who can use it, and how we can integrate its "best practices" right now.

## 1. How It Builds a Research Paper (The Pipeline)
The repository defines a highly structured, multi-stage pipeline designed to prevent AI hallucinations and maintain academic rigor. It relies on a "Human-in-the-loop" philosophy rather than full automation.

*   **Stage 1: Deep Research (13 Agents)**
    *   It starts with a **Socratic Dialogue** where an AI mentor guides the human researcher to define the research question (RQ) and methodology blueprint. 
    *   It uses a "PRISMA" systematic review approach and intent detection to ensure the AI doesn't rush to conclusions.
*   **Stage 2: Writing (12 Agents)**
    *   Generates the paper using "Style Calibration" (learning the author's voice) and "Writing Quality Checks" (removing AI-isms). 
    *   Includes an "Anti-leakage protocol" and visual (VLM) figure verification.
*   **Stage 2.5 & 4.5: Integrity Verification Gates (Crucial Step)**
    *   Before peer review, it runs an **Integrity Report**. It cross-references every single citation against real databases (Semantic Scholar, Crossref, OpenAlex, arXiv) to ensure no citations are hallucinated.
*   **Stage 3: Peer Review (7 Agents)**
    *   Features an Editor-in-Chief (EIC), three dynamic reviewers, and a **Devil's Advocate (DA)**.
    *   **Concession Threshold Protocol**: The DA is programmed to fiercely attack the paper's premises and is mathematically forbidden from "agreeing" with the user too quickly to prevent AI sycophancy.

## 2. Who Can Use It?
*   **Target Audience:** Human researchers augmented by AI. The creators emphasize: *"AI is your copilot, not the pilot... The goal is quality, not cheating."*
*   **Technical Environment:** It is built as a plugin specifically for **Claude Code CLI** or **Codex**. Users install it via the terminal (`/plugin install academic-research-skills`) to gain access to commands like `/ars-plan` or `/ars-lit-review`.

## 3. How We Can "Get the Best Out of It"
Even though I cannot directly install those Claude-specific plugins into my own architecture, **I can adopt their exact cognitive frameworks and rigorous methodologies for our project:**

1.  **Socratic Planning:** Before writing the next paper or section, we can enter "Socratic Mode." I will act as a mentor, asking you challenging questions about your premises rather than immediately generating text.
2.  **Deterministic Citation Checks:** I can manually verify every citation we use against real online databases to ensure 100% accuracy, adopting the "Integrity Gate" mindset.
3.  **Devil's Advocate Review:** Once we draft a paper, I can simulate the "Devil's Advocate" agent. I will scrutinize the methodology (like the PCM-16 quantization noise handling) and refuse to back down unless mathematically proven otherwise, ensuring your paper survives real-world peer review.
4.  **Data Access Levels:** We can label our data (e.g., your DWT-SVD test results) as `verified_only` so we never hallucinate experimental results.
