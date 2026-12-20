# AI Virtual Jewellery Try-On

A full-stack AI application that allows users to virtually try jewellery before purchasing it. Users can upload a face or hand image, select a jewellery item from the catalogue (or upload their own), and generate a realistic try-on image using Google's Gemini image generation model.

This project was developed as part of the **Backend Intern Assignment** for **Sixth Dimension Labs**.

---

## Demo
https://drive.google.com/file/d/15tgkSH_kAsLlS5ltgVH4oQ0B69GT5qw6/view?usp=drivesdk


# Project Overview

The application follows a simple workflow.

1. Upload a face image or a hand image.
2. Choose a jewellery item from the built-in catalogue or upload your own jewellery image.
3. The backend validates both images.
4. Google Gemini (Nano Banana Pro) generates a realistic try-on image.
5. The generated image is stored locally.
6. The frontend displays the original and the try-on side by side.

The project was designed to keep the backend modular so that AI providers can be replaced without changing the API or frontend.

---

# Features

### Image Upload

- Upload face images for:
  - Necklaces
  - Earrings
  - Nose pins and nose rings
  - Maang tikka

- Upload hand images for:
  - Rings
  - Bracelets
  - Bangles
  - Watches

- Upload custom jewellery images.

---

### Jewellery Catalogue

The application includes a small jewellery catalogue containing multiple sample products.

Current catalogue includes:

- Diamond Ring
- Gold Necklace
- Pearl Earrings
- Silver Bracelet
- Classic Watch
- Diamond Pendant

---

### AI Image Generation

Uses **Google Gemini Nano Banana Pro** to:

- Preserve facial identity
- Preserve hand structure
- Preserve lighting
- Preserve skin tone
- Keep jewellery design unchanged
- Blend jewellery naturally with the uploaded image

---

### Validation

Before any AI request is sent:

- Image format is validated.
- File size is checked.
- Image dimensions are verified.
- Invalid or corrupted images are rejected.

---

### Local Storage

Everything is stored locally.

This includes:

- Uploaded images
- Generated try-on images

No cloud storage is required.

---

# Tech Stack

## Backend

- Python
- FastAPI
- Pydantic
- Google GenAI SDK
- Pillow
- AnyIO
- HTTPX

## Frontend

- React
- TypeScript
- Vite
- Tailwind CSS
- Axios

## AI Models

### Image Generation

Google Gemini

Model used:

```

gemini-3-pro-image-preview

```

---

# Project Structure

```

virtual-tryon/

├── backend/
│
├── app/
│ ├── api/
│ ├── core/
│ ├── models/
│ ├── prompts/
│ ├── schemas/
│ ├── services/
│ └── utils/
│
├── storage/            (created at runtime, git-ignored)
│ ├── uploads/
│ └── outputs/
│   └── images/
│
├── tests/
│
├── requirements.txt
└── .env.example

frontend/

├── public/
│ └── jewellery/
│
├── src/
│ ├── api/
│ ├── components/
│ ├── hooks/
│ └── data/
│
└── package.json

docs/
README.md

```

---

# System Architecture

```

                 React Frontend
                        │
                        │
                Upload Images
                        │
                        ▼
              FastAPI Backend API
                        │
        ┌───────────────┼───────────────┐
        │               │               │
        ▼               ▼               ▼
 Validation      Prompt Builder    Storage Service
        │               │
        └───────────────┼───────────────┘
                        ▼
              Gemini Image Provider
                        │
                        ▼
             Generated Try-On Image
                        │
                        ▼
                  Frontend Display

```

---

# Why this architecture?

Instead of placing all AI logic inside the API routes, the project separates each responsibility into independent services.

This makes it easier to:

- replace AI providers
- test the application without calling external APIs
- maintain the codebase
- add new providers in the future

The frontend never communicates directly with Gemini. Every request goes through the backend, which handles validation, prompt generation, storage and error handling.

---
# Installation

## Prerequisites

Before running the project, make sure the following are installed:

- Python 3.11 or later
- Node.js 18 or later
- npm
- Git

You will also need:

- A Google AI Studio API key (Gemini)

---

# Clone the Repository

```bash
git clone https://github.com/satwikpwork-cyber/virtual-tryon-gemini

cd virtual-tryon-gemini
```

---

# Backend Setup

Move into the backend directory.

```bash
cd backend
```

Create a virtual environment.

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the required packages.

```bash
pip install -r requirements.txt
```

Create a `.env` file by copying the example.

```bash
cp .env.example .env
```

Open `.env` and set `GEMINI_API_KEY` to your Google AI Studio key. The backend
refuses to start without it while `GEMINI_PROVIDER=google`. To try the app
without a key, set `GEMINI_PROVIDER=fake`: the "try-on" then returns your photo
unchanged.

Now start the backend server.

```bash
uvicorn app.main:app --reload
```

The backend will run at:

```
http://127.0.0.1:8000
```

Swagger documentation:

```
http://127.0.0.1:8000/docs
```

---

# Frontend Setup

Open another terminal.

```bash
cd frontend
```

Install dependencies.

```bash
npm install
```

Run the development server.

```bash
npm run dev
```

The frontend will start on

```
http://localhost:5173
```

---

# Environment Variables

The application is configured entirely through environment variables.

Below are the most important ones.

| Variable | Description |
|------------|------------|
| GEMINI_PROVIDER | AI provider for image generation |
| GEMINI_API_KEY | Google AI Studio API key |
| GEMINI_MODEL | Gemini image generation model |
| STORAGE_DIR | Local storage directory |

The repository already contains a `.env.example` file with all available options.

---

# APIs Used

## 1. Google Gemini

Used for generating the jewellery try-on image.

Model used:

```
gemini-3-pro-image-preview
```

API Key:

Google AI Studio

https://aistudio.google.com/

Generate an API key and add it to:

```
backend/.env
```

Example:

```env
GEMINI_API_KEY=YOUR_API_KEY
```

---

# Running the Application

Start both backend and frontend.

1. Upload a face image or hand image.
2. Choose a jewellery item.
3. Click **Generate Try-On**.
4. Wait for Gemini to generate the result.
5. View or download the final image.

---

# API Endpoints

## Upload Image

```
POST /api/v1/uploads
```

Uploads and validates a user or jewellery image.

---

## Generate Try-On

```
POST /api/v1/try-on
```

Uses Gemini to generate a realistic jewellery try-on.

---

## Download Image

```
GET /api/v1/results/{result_id}
```

Returns the generated image.

---

# Gemini Prompt Design

One of the main goals while designing the prompt was to make the generated jewellery look natural without changing the user's identity.
The frontend chooses the correct user image from the jewellery category: face images are used for necklaces, earrings, nose pins and maang tikka, and hand images for rings, bracelets, bangles and watches.
Special attention was given to preserving the user's facial features, hand shape, skin tone, lighting, and background. The prompt also instructs Gemini to keep the jewellery's original colour, material, and design unchanged so that the output closely matches the catalogue image.
Each category has its own block covering placement, real-world scale, fit and physics, the styles to recognise (for example chokers, jhumkas, naths, stacked bangles) and edge cases such as hidden ears, sleeves or jewellery the person already wears. See [docs/PROMPT_DESIGN.md](docs/PROMPT_DESIGN.md) for the full design.

---

# Screenshots


## Home Page

<img width="959" height="538" alt="Screenshot 2026-07-06 180546" src="https://github.com/user-attachments/assets/e9cab0f1-a1b3-4abf-8d4c-1c708e32e2e1" />


---

## Jewellery Catalogue

<img width="959" height="539" alt="Screenshot 2026-07-06 180754" src="https://github.com/user-attachments/assets/963450de-94c4-4dd2-b054-e8c37e973c11" />


---

## Generated Try-On

<img width="526" height="410" alt="Screenshot 2026-07-06 031638" src="https://github.com/user-attachments/assets/a4f5364a-f83f-4488-a9e7-e846a3feae67" />

<img width="959" height="539" alt="Screenshot 2026-07-06 164710" src="https://github.com/user-attachments/assets/fcb8b38a-4831-44c9-9db4-cecbcb6be4af" />

<img width="1024" height="1024" alt="019f36e38c17741bb23a3f900652a89b" src="https://github.com/user-attachments/assets/5b9875e8-ef10-47a8-acf5-d7255aa99830" />



---

# Future Improvements

Some improvements that could be added in future versions include:

- Clothing try-on support (Part 2 of the assignment)
- User authentication

---

# Author

**Aditya Mengawade**

Backend Intern Assignment

Sixth Dimension Labs
