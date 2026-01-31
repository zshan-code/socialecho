# 🌐 SocialEcho

A modern, full-stack social networking platform with intelligent content moderation and advanced authentication mechanisms.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Architecture](#architecture)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation & Setup](#installation--setup)
- [Configuration](#configuration)
- [Running the Application](#running-the-application)
- [API Documentation](#api-documentation)
- [Development](#development)
- [Contributing](#contributing)
- [License](#license)
- [Support](#support)

---

## 🎯 Overview

**SocialEcho** is a comprehensive social networking platform designed to foster meaningful community interactions while maintaining content integrity through automated moderation. The platform combines a modern React frontend, a robust Node.js backend, and an intelligent Python-based content classifier to create a safe and engaging social experience.

The system implements context-based authentication to enhance security and automated content analysis to maintain community standards across diverse topic categories.

---

## ✨ Features

### Core Social Features
- **User Management**: Authentication, profiles, and user preferences
- **Community System**: Create, manage, and join communities with customizable settings
- **Posts & Engagement**: Create posts, comments, and interact with community content
- **Content Discovery**: Advanced search functionality across posts and communities
- **Admin Dashboard**: Comprehensive administrative tools for platform management

### Security & Moderation
- **JWT-based Authentication**: Secure token-based access control
- **Context-based Authentication**: Multi-factor authentication with geolocation and device tracking
- **Automated Content Moderation**: AI-powered content classification across 18+ categories
- **User Reporting System**: Community-driven content reporting and moderation
- **Rate Limiting**: Prevent abuse with request throttling
- **Data Encryption**: Secure sensitive data with encryption

### Administrative Features
- **Moderation Rules**: Customize content moderation rules
- **Moderator Management**: Assign and manage community moderators
- **User Analytics**: Track user activity and platform metrics
- **Audit Logging**: Comprehensive activity logging for compliance

### User Experience
- **Responsive Design**: Mobile-first responsive interface with Tailwind CSS
- **Real-time Updates**: Dynamic content updates and notifications
- **Community Categorization**: Intelligent post categorization based on content
- **User Preferences**: Customizable notification and privacy settings

---

## 🛠 Tech Stack

### Frontend
- **React 18.2**: Modern UI library with hooks
- **Redux & Redux Toolkit**: State management
- **React Router 6**: Client-side routing
- **Tailwind CSS**: Utility-first CSS framework
- **Axios**: HTTP client for API communication
- **React Icons & Headless UI**: UI components and utilities

### Backend
- **Node.js & Express 4**: RESTful API server
- **MongoDB**: NoSQL database with Mongoose ODM
- **Passport.js**: Authentication middleware
- **JWT**: Token-based authentication
- **Express Validator**: Input validation
- **Nodemailer**: Email notifications
- **Morgan & Winston**: Logging
- **Multer**: File upload handling
- **Express Rate Limit**: Request throttling

### ML/Content Classification
- **Python 3.6+**: Classifier service
- **Flask**: Lightweight web framework
- **Hugging Face Transformers**: NLP models (BART-large-mnli)
- **PyTorch**: Deep learning framework
- **Docker**: Containerization for classifier

### DevOps & Tools
- **Docker**: Container orchestration
- **ESLint & Prettier**: Code quality and formatting
- **Jest**: Testing framework
- **Nodemon**: Development server
- **Husky**: Git hooks

---

## 🏗 Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     React Frontend                          │
│                   (Port: 3000)                              │
│              - Redux State Management                       │
│              - Responsive UI (Tailwind CSS)                │
└────────────────────┬────────────────────────────────────────┘
                     │ Axios HTTP Requests
                     ▼
┌─────────────────────────────────────────────────────────────┐
│                   Express.js Backend                        │
│                   (Port: 4000)                              │
│         ┌─────────────────────────────────────┐            │
│         │  RESTful API Routes                 │            │
│         │  - Auth  - Posts  - Communities     │            │
│         │  - Users - Admin  - Search          │            │
│         └─────────────────────────────────────┘            │
│         ┌─────────────────────────────────────┐            │
│         │  Middleware Stack                   │            │
│         │  - JWT Auth - Rate Limiting         │            │
│         │  - Logging - Validation             │            │
│         └─────────────────────────────────────┘            │
└────┬─────────────────────────────────────┬──────────────────┘
     │ MongoDB Queries                     │ HTTP Requests
     ▼                                      ▼
┌────────────────────┐         ┌──────────────────────────────┐
│  MongoDB           │         │  Python Classifier API       │
│  Database          │         │  (Port: 5000)                │
│                    │         │                              │
│ Collections:       │         │ - Zero-shot Classification   │
│ - Users            │         │ - 18+ Content Categories     │
│ - Posts            │         │ - BART-large-mnli Model      │
│ - Communities      │         │ - Docker Containerized       │
│ - Comments         │         └──────────────────────────────┘
│ - Reports          │
└────────────────────┘
```

---

## 📁 Project Structure

```
SocialEcho/
├── client/                          # React Frontend Application
│   ├── public/                      # Static files
│   ├── src/
│   │   ├── components/              # Reusable React components
│   │   │   ├── admin/              # Admin panel components
│   │   │   ├── community/          # Community-related components
│   │   │   ├── post/               # Post components
│   │   │   ├── profile/            # User profile components
│   │   │   ├── modals/             # Modal dialogs
│   │   │   ├── loader/             # Loading components
│   │   │   └── shared/             # Shared utility components
│   │   ├── pages/                   # Page components (route-based)
│   │   ├── redux/                   # Redux store and slices
│   │   ├── hooks/                   # Custom React hooks
│   │   ├── middlewares/             # Redux middlewares
│   │   ├── utils/                   # Utility functions
│   │   ├── assets/                  # Images, fonts, etc.
│   │   ├── App.jsx                  # Root component
│   │   └── index.jsx                # Entry point
│   └── package.json                 # Frontend dependencies
│
├── server/                          # Node.js/Express Backend
│   ├── routes/                      # API route definitions
│   │   ├── admin.route.js
│   │   ├── auth.route.js
│   │   ├── community.route.js
│   │   ├── post.route.js
│   │   ├── user.route.js
│   │   └── context-auth.route.js
│   ├── controllers/                 # Route handlers and business logic
│   ├── models/                      # MongoDB data models
│   ├── middlewares/                 # Express middleware
│   │   ├── auth/                   # Authentication middleware
│   │   ├── logger/                 # Logging middleware
│   │   ├── limiter/                # Rate limiting
│   │   ├── post/                   # Post-related middleware
│   │   └── users/                  # User-related middleware
│   ├── services/                    # Business logic services
│   │   ├── apiServices.js          # External API calls
│   │   ├── analyzeContent.js       # Content analysis
│   │   ├── processPost.js          # Post processing
│   │   ├── categoryFilterService.js # Category filtering
│   │   └── manageClassifier.js     # Classifier management
│   ├── config/                      # Configuration files
│   │   ├── database.js             # MongoDB connection
│   │   └── passport.js             # Passport strategies
│   ├── utils/                       # Utility functions
│   ├── scripts/                     # Admin utility scripts
│   ├── data/                        # Static data files
│   ├── app.js                       # Express application setup
│   ├── package.json                 # Backend dependencies
│   └── admin_tool.sh                # Admin CLI tool
│
├── classifier_server/               # Python ML Classifier
│   ├── classifier_api.py            # Flask API server
│   ├── requirements.txt              # Python dependencies
│   ├── Dockerfile                   # Docker configuration
│   └── README.md                    # Classifier documentation
│
├── resources/                       # Project resources
├── LICENSE                          # MIT License
└── README.md                        # This file
```

---

## 📦 Prerequisites

Before you begin, ensure you have the following installed:

### Required
- **Node.js** (v16.x or higher) - [Download](https://nodejs.org/)
- **npm** (v8.x or higher) - Comes with Node.js
- **MongoDB** (v5.x or higher) - [Download](https://www.mongodb.com/try/download/community)
- **Python** (v3.6 or higher) - [Download](https://www.python.org/)
- **Git** - [Download](https://git-scm.com/)

### Optional
- **Docker** & **Docker Compose** - For containerized deployment

---

## 🚀 Installation & Setup

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd SocialEcho
```

### 2. Backend Setup (Node.js/Express)

```bash
cd server

# Install dependencies
npm install

# Create environment file
cp .env.example .env

# Update .env with your configuration (see Configuration section)

# Return to root
cd ..
```

### 3. Frontend Setup (React)

```bash
cd client

# Install dependencies
npm install

# Return to root
cd ..
```

### 4. Classifier Server Setup (Python)

```bash
cd classifier_server

# Create virtual environment (optional but recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install Python dependencies
pip install -r requirements.txt

# Return to root
cd ..
```

---

## ⚙️ Configuration

### Backend Environment Variables (`.env`)

Create a `.env` file in the `server/` directory:

```env
# Server Configuration
PORT=4000
NODE_ENV=development

# Database Configuration
MONGODB_URI=mongodb://localhost:27017/socialecho

# JWT Configuration
JWT_SECRET=your_jwt_secret_key_here
JWT_EXPIRE=7d

# Email Configuration (for notifications)
EMAIL_USER=your_email@gmail.com
EMAIL_PASSWORD=your_app_password

# External APIs
CLASSIFIER_API_URL=http://localhost:5000

# Session Configuration
SESSION_SECRET=your_session_secret_key_here

# CORS Configuration
CORS_ORIGIN=http://localhost:3000

# File Upload Configuration
MAX_FILE_SIZE=10485760
UPLOAD_PATH=./assets/userFiles
```

### Frontend Configuration (`.env`)

Create a `.env` file in the `client/` directory:

```env
REACT_APP_API_URL=http://localhost:4000
REACT_APP_ENV=development
```

### Classifier Configuration

The classifier uses environment variables or can be configured via `classifier_api.py`. Default model is `facebook/bart-large-mnli`.

---

## 🎮 Running the Application

### Option 1: Run All Services Separately

**Terminal 1 - Backend Server:**
```bash
cd server
npm start
```

**Terminal 2 - Frontend Application:**
```bash
cd client
npm start
```

**Terminal 3 - Classifier Service:**
```bash
cd classifier_server

# Activate virtual environment (if created)
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Run classifier
python classifier_api.py
```

The application will be available at:
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:4000
- **Classifier API**: http://localhost:5000

### Option 2: Using Docker (Classifier Only)

If you prefer not to install Python locally, you can build and run the Docker image:

```bash
cd classifier_server
docker build -t socialecho-classifier:latest .
docker run -p 5000:5000 socialecho-classifier:latest
```

### Production Mode

```bash
# Backend
cd server
npm run production

# Frontend
cd client
npm run build
npm install -g serve
serve -s build
```

---

## 📚 API Documentation

### Authentication Endpoints
- `POST /api/auth/register` - User registration
- `POST /api/auth/login` - User login
- `POST /api/auth/context-auth` - Context-based authentication

### User Endpoints
- `GET /api/users/:id` - Get user profile
- `PUT /api/users/:id` - Update user profile
- `GET /api/users/search` - Search users

### Post Endpoints
- `POST /api/posts` - Create post
- `GET /api/posts` - List posts
- `PUT /api/posts/:id` - Update post
- `DELETE /api/posts/:id` - Delete post
- `POST /api/posts/:id/comments` - Add comment

### Community Endpoints
- `POST /api/communities` - Create community
- `GET /api/communities` - List communities
- `PUT /api/communities/:id` - Update community
- `POST /api/communities/:id/join` - Join community

### Admin Endpoints
- `GET /api/admin/users` - List all users
- `GET /api/admin/reports` - View reports
- `POST /api/admin/moderators` - Manage moderators

### Classifier API

**Endpoint**: `POST /classify`

**Request**:
```json
{
  "text": "Your text content here"
}
```

**Response**:
```json
{
  "response": {
    "categories": [
      {
        "label": "Programming",
        "score": 0.85
      },
      {
        "label": "Science and technology",
        "score": 0.10
      }
    ]
  }
}
```

---

## 👨‍💻 Development

### Adding Dependencies

**Backend**:
```bash
cd server
npm install package-name
```

**Frontend**:
```bash
cd client
npm install package-name
```

**Classifier**:
```bash
cd classifier_server
pip install package-name
pip freeze > requirements.txt
```

### Code Quality

**Format Code** (Frontend & Backend):
```bash
npm run format
```

**Lint Code**:
```bash
npm run lint
```

**Run Tests**:
```bash
npm test
```

### Key Scripts

**Backend**:
- `npm start` - Start development server with nodemon
- `npm run production` - Run in production mode

**Frontend**:
- `npm start` - Start development server
- `npm run build` - Build for production
- `npm test` - Run tests

---

## 🤝 Contributing

We welcome contributions! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Code Guidelines
- Follow the existing code style
- Use meaningful commit messages
- Update documentation for significant changes
- Test your changes before submitting

---

## 💬 Support & Contact

For support, questions, or suggestions:

- **Email**: zshan.code@gmail.com
- **Documentation**: Check the `Readme.md` files in individual folders

---

## 🙏 Acknowledgments

- **Hugging Face Transformers** - For the zero-shot classification model
- **MongoDB** - For database solutions
- **React Community** - For the amazing UI library
- **Express.js** - For the robust backend framework

---

## 📊 Project Statistics

- **Languages**: JavaScript, React, Python, MongoDB
- **Lines of Code**: 10,000+
- **API Endpoints**: 30+
- **Database Collections**: 12+
- **Content Categories**: 18+
- **Code Quality**: ESLint, Prettier, Jest


Last Updated: February 21, 2026
