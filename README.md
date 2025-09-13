# Citizen Data Vault - Blockchain Security System

# **Built with ❤️ || Team Seekers**

A comprehensive blockchain-based citizen data management system with secure authentication, transaction management, and multi-language support.

## 🚀 Features

### 🔐 Authentication System
- **Role-based Login**: Separate interfaces for citizens and administrators
- **Secure Authentication**: Demo credentials for testing
- **Session Management**: Persistent login state with logout functionality

### 👤 Citizen Dashboard
- **Transaction Overview**: View total, pending, and completed transactions
- **Transaction History**: Search and filter personal transactions
- **Create Transactions**: Submit new blockchain transactions
- **Recent Activity**: Real-time activity feed
- **Multi-language Support**: English and Arabic interface

### 🔧 Admin Panel
- **Blockchain Visualization**: Interactive blockchain explorer
- **Block Management**: Add new blocks to the chain
- **Chain Validation**: Real-time blockchain integrity checking
- **Simulation Tools**: Automated transaction simulation
- **Advanced Controls**: Chain reset and management tools

### 🎨 User Experience
- **Dark/Light Mode**: Toggle between themes with persistence
- **Responsive Design**: Mobile-friendly interface
- **Smooth Animations**: Framer Motion powered transitions
- **Real-time Updates**: Live blockchain status and notifications
- **Accessibility**: WCAG compliant design

## 🛠️ Technology Stack

### Frontend
- **React 18**: Modern React with hooks and functional components
- **Vite**: Fast development server and build tool
- **Tailwind CSS**: Utility-first CSS framework
- **Shadcn/UI**: High-quality component library
- **Framer Motion**: Smooth animations and transitions
- **Lucide Icons**: Beautiful icon library
- **Sonner**: Toast notifications

### Backend
- **Flask**: Python web framework
- **Flask-CORS**: Cross-origin resource sharing
- **Flask-SQLAlchemy**: Database ORM
- **RESTful API**: Clean API design

## 📦 Installation

### Prerequisites
- Node.js 18+ and npm
- Python 3.8+
- Git

### Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

### Backend Setup
```bash
cd backend
pip install -r requirements.txt
python src/main.py
```

## 🔑 Demo Credentials

### Citizen Access
- **Username**: `citizen`
- **Password**: Any password (demo mode)
- **Features**: Transaction management, personal dashboard

### Admin Access
- **Username**: `admin`
- **Password**: Any password (demo mode)
- **Features**: Full blockchain management, advanced tools

### Additional User
- **Username**: `user`
- **Password**: Any password (demo mode)
- **Features**: Citizen-level access

## 🌐 API Endpoints

### Blockchain Operations
- `GET /api/blockchain` - Retrieve full blockchain
- `POST /api/blocks` - Add new block
- `GET /api/blocks/{id}` - Get specific block
- `POST /api/validate` - Validate blockchain integrity

### Transaction Management
- `GET /api/transactions` - Get all transactions
- `POST /api/transactions` - Create new transaction
- `GET /api/transactions/user/{id}` - Get user transactions

## 🎯 Usage Guide

### For Citizens
1. **Login**: Use "citizen" as username with any password
2. **Dashboard**: View your transaction overview and statistics
3. **Create Transaction**: Select transaction type and add description
4. **View History**: Browse and search your transaction history
5. **Settings**: Toggle dark mode and change language

### For Administrators
1. **Login**: Use "admin" as username with any password
2. **Blockchain View**: Explore the complete blockchain
3. **Add Blocks**: Create new blocks with citizen data
4. **Simulation**: Run automated transaction simulations
5. **Validation**: Monitor blockchain integrity

## 🔧 Configuration

### Environment Variables
```bash
# Frontend (.env)
VITE_API_URL=http://localhost:5000

# Backend (.env)
FLASK_ENV=development
FLASK_DEBUG=True
DATABASE_URL=sqlite:///blockchain.db
```

### Customization
- **Themes**: Modify Tailwind config for custom colors
- **Languages**: Add translations in `src/translations.js`
- **Transaction Types**: Update types in dashboard components
- **Blockchain Rules**: Modify validation logic in backend

## 🚀 Deployment

### Frontend Deployment
```bash
npm run build
# Deploy dist/ folder to your hosting service
```

### Backend Deployment
```bash
# Using Gunicorn
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 src.main:app
```

## 📱 Mobile Support

The application is fully responsive and optimized for:
- **Mobile Phones**: Touch-friendly interface
- **Tablets**: Adaptive layout
- **Desktop**: Full-featured experience
- **Cross-browser**: Chrome, Firefox, Safari, Edge

## 🔒 Security Features

- **Input Validation**: Comprehensive form validation
- **XSS Protection**: Sanitized user inputs
- **CORS Configuration**: Secure cross-origin requests
- **Session Security**: Secure authentication handling
- **Data Encryption**: Blockchain hash verification

## 🌍 Internationalization

### Supported Languages
- **English**: Complete interface translation
- **Arabic**: RTL support with full translation


## 📊 Blockchain Structure

### Block Format
```json
{
  "index": 0,
  "citizen_id": "EG-12345678901234",
  "data": {
    "type": "National ID",
    "fields": {
      "description": "Transaction description",
      "created_by": "citizen"
    }
  },
  "action": "register",
  "authorized_by": "Citizen Portal",
  "timestamp": "2025-08-09T02:54:00.000Z",
  "previous_hash": "0",
  "current_hash": "abc123..."
}
```

## ✅ Testing Results

### Functionality Tested
- ✅ **Login System**: Working perfectly with role-based access
- ✅ **Citizen Dashboard**: All tabs and features functional
- ✅ **Transaction Creation**: Successfully creates and displays transactions
- ✅ **Dark/Light Mode**: Seamless theme switching
- ✅ **Language Toggle**: English/Arabic switching works
- ✅ **Input Fields**: Fixed bug - now accepts full text input
- ✅ **Responsive Design**: Mobile and desktop layouts working
- ✅ **Real-time Updates**: Transaction counters update correctly

### Demo Flow
1. Access login page with blockchain status display
2. Login as "citizen" to access citizen dashboard
3. View transaction overview with statistics
4. Create new transactions with dropdown selection
5. Toggle between dark/light modes
6. Switch languages between English/Arabic
7. Logout and login as "admin" for blockchain management

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## 🙏 Acknowledgments

- **Shadcn/UI**: Beautiful component library
- **Tailwind CSS**: Excellent utility framework
- **Framer Motion**: Smooth animations
- **React Team**: Amazing framework
- **Flask Team**: Reliable backend framework


---

**Built with ❤️ || Team Seekers**