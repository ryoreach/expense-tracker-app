# Expense Tracker Pro - Full Stack Application 🚀

A modern, feature-rich expense tracking application with a beautiful UI and powerful backend API.

## 🌟 Features

### Frontend Features
- ✨ **Modern UI** with gradient backgrounds and smooth animations
- 📊 **Real-time Statistics** - Total expenses, average per day, top category
- 📅 **Time-based Filtering** - View expenses by Today, Week, Month, or All Time
- 🏷️ **Category Management** - Organize expenses by Food, Transport, Entertainment, etc.
- 📈 **Visual Breakdown** - See spending by category with progress bars
- 💾 **Export Options** - Download data as CSV or JSON
- 📱 **Responsive Design** - Works perfectly on mobile, tablet, and desktop
- 💨 **Fast & Lightweight** - No build process required, runs in browser
- 🎨 **Beautiful Animations** - Smooth transitions and micro-interactions

### Backend Features
- 🔌 **RESTful API** - Clean, documented API endpoints
- 💾 **SQLite Database** - Persistent data storage
- 📊 **Advanced Statistics** - Calculate trends and insights
- 🔍 **Flexible Filtering** - Filter by date range, category, and more
- 📤 **Export Functionality** - CSV and JSON export endpoints
- 💰 **Budget Management** - Set and track budgets per category
- 🔒 **CORS Enabled** - Ready for cross-origin requests
- ⚡ **Fast Performance** - Optimized queries and caching

## 📁 Project Structure

```
expense-tracker-pro/
├── expense-tracker-app.html    # Frontend (Single-page app)
├── app.py                       # Backend API (Flask)
├── requirements.txt             # Python dependencies
├── expenses.db                  # SQLite database (auto-created)
├── README.md                    # This file
└── deployment/
    ├── vercel.json             # Vercel configuration
    ├── netlify.toml            # Netlify configuration
    └── render.yaml             # Render configuration
```

## 🚀 Quick Start

### Option 1: Frontend Only (Local Storage)

The simplest way to get started - just open the HTML file:

1. Open `expense-tracker-app.html` in your browser
2. Start tracking expenses!

Data is stored in your browser's localStorage.

### Option 2: Full Stack (Frontend + Backend)

Run the complete application with backend API:

#### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

#### Installation

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Start the backend server:**
   ```bash
   python app.py
   ```
   
   The API will start on `http://localhost:5000`

3. **Update the frontend:**
   
   Edit `expense-tracker-app.html` and update the API base URL:
   ```javascript
   const API_BASE_URL = 'http://localhost:5000/api';
   ```

4. **Open the frontend:**
   - Open `expense-tracker-app.html` in your browser
   - Or serve it with a simple HTTP server:
     ```bash
     python -m http.server 8080
     ```
   - Visit `http://localhost:8080/expense-tracker-app.html`

## 📡 API Documentation

### Base URL
```
http://localhost:5000/api
```

### Endpoints

#### Health Check
```
GET /api/health
```
Returns server status.

#### Get Expenses
```
GET /api/expenses?period=week&category=Food
```
Query parameters:
- `period`: all | today | week | month
- `category`: Filter by category name
- `start_date`: YYYY-MM-DD
- `end_date`: YYYY-MM-DD

#### Create Expense
```
POST /api/expenses
Content-Type: application/json

{
  "amount": 45.99,
  "category": "Food",
  "description": "Lunch at restaurant",
  "date": "2025-01-30"
}
```

#### Update Expense
```
PUT /api/expenses/{id}
Content-Type: application/json

{
  "amount": 50.00,
  "category": "Food",
  "description": "Updated description",
  "date": "2025-01-30"
}
```

#### Delete Expense
```
DELETE /api/expenses/{id}
```

#### Get Statistics
```
GET /api/statistics?period=month
```
Returns total, count, average, and category breakdown.

#### Export CSV
```
GET /api/export/csv?period=month
```
Downloads expenses as CSV file.

#### Export JSON
```
GET /api/export/json?period=week
```
Downloads expenses as JSON file.

#### Budget Management
```
GET /api/budgets              # Get all budgets
POST /api/budgets             # Create/update budget
DELETE /api/budgets/{id}      # Delete budget
```

## 🌐 Deployment Options

### 1. Deploy Frontend to Netlify (Free)

**Netlify** is perfect for hosting the frontend as a static site.

1. Create a free account at [netlify.com](https://netlify.com)
2. Drag and drop `expense-tracker-app.html` into Netlify Drop
3. Your site is live! Get a URL like `your-app.netlify.app`

**Or use Netlify CLI:**
```bash
npm install -g netlify-cli
netlify deploy --prod
```

### 2. Deploy Backend to Render (Free)

**Render** offers free hosting for backend APIs.

1. Create account at [render.com](https://render.com)
2. Click "New +" → "Web Service"
3. Connect your GitHub repo or upload files
4. Configure:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
   - **Environment:** Python 3
5. Click "Create Web Service"

Your API will be live at `https://your-app.onrender.com`

### 3. Deploy Backend to Railway (Free)

1. Visit [railway.app](https://railway.app)
2. Create new project
3. Deploy from GitHub or upload files
4. Railway auto-detects Flask and deploys
5. Get your live URL

### 4. Deploy Backend to Heroku

Create `Procfile`:
```
web: gunicorn app:app
```

Deploy:
```bash
heroku create your-expense-tracker
git push heroku main
```

### 5. Deploy Full Stack to Vercel

Create `vercel.json`:
```json
{
  "version": 2,
  "builds": [
    {
      "src": "app.py",
      "use": "@vercel/python"
    },
    {
      "src": "expense-tracker-app.html",
      "use": "@vercel/static"
    }
  ],
  "routes": [
    {
      "src": "/api/(.*)",
      "dest": "app.py"
    },
    {
      "src": "/(.*)",
      "dest": "expense-tracker-app.html"
    }
  ]
}
```

Deploy:
```bash
npm i -g vercel
vercel
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file for configuration:

```env
# Flask Configuration
FLASK_ENV=production
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///expenses.db

# CORS Settings
ALLOWED_ORIGINS=https://your-frontend-domain.com

# Port Configuration
PORT=5000
```

### Database Configuration

The app uses SQLite by default. To use PostgreSQL (for production):

1. Install PostgreSQL adapter:
   ```bash
   pip install psycopg2-binary
   ```

2. Update `app.py` to use PostgreSQL connection string
3. Set `DATABASE_URL` environment variable

## 📊 Usage Examples

### Adding an Expense
1. Fill in amount, category, description, and date
2. Click "Add Expense"
3. See it appear in the list immediately

### Viewing Summaries
- Click **"Today"** tab to see today's expenses
- Click **"This Week"** for last 7 days
- Click **"This Month"** for last 30 days
- Use category filter to narrow results

### Exporting Data
1. Select your desired time period
2. Click "Export CSV" or "Export JSON"
3. File downloads automatically

## 🎨 Customization

### Changing Colors

Edit CSS variables in `expense-tracker-app.html`:

```css
:root {
    --primary: #FF6B35;        /* Main brand color */
    --secondary: #004E89;       /* Secondary color */
    --accent: #FFD23F;          /* Accent color */
    --success: #06D6A0;         /* Success messages */
    --danger: #EF476F;          /* Error messages */
}
```

### Adding Categories

Update the categories array in JavaScript:

```javascript
const categories = [
    'Food', 
    'Transport', 
    'Entertainment', 
    'Shopping', 
    'Bills', 
    'Health', 
    'Other',
    'Education',  // Add your custom categories
    'Travel'
];
```

## 🔐 Security Considerations

For production deployment:

1. **Add Authentication** - Implement user login/registration
2. **Use HTTPS** - Always use SSL certificates
3. **Validate Input** - Sanitize all user inputs
4. **Rate Limiting** - Prevent API abuse
5. **Environment Variables** - Never commit secrets to git
6. **Database Backups** - Regular automated backups

## 📱 Mobile App (Future Enhancement)

Consider wrapping in:
- **React Native** for iOS/Android
- **Ionic** for cross-platform
- **Flutter** for native performance

## 🤝 Contributing

Contributions welcome! Here are ways to contribute:

- Report bugs and issues
- Suggest new features
- Submit pull requests
- Improve documentation

## 📄 License

This project is open source and available under the MIT License.

## 🆘 Troubleshooting

### Frontend not connecting to backend?
- Check CORS settings in `app.py`
- Verify API_BASE_URL in frontend code
- Ensure backend is running

### Database errors?
- Delete `expenses.db` and restart
- Check file permissions
- Verify SQLite is installed

### Port already in use?
- Change port in `app.py`: `app.run(port=5001)`
- Or kill the process using the port

## 📞 Support

Need help? Check:
- GitHub Issues
- API Documentation above
- Flask Documentation: [flask.palletsprojects.com](https://flask.palletsprojects.com)
- React Documentation: [react.dev](https://react.dev)

## 🎯 Roadmap

Future features planned:
- [ ] User authentication and multi-user support
- [ ] Budget alerts and notifications
- [ ] Recurring expense templates
- [ ] Receipt photo upload
- [ ] Data visualization with charts
- [ ] Currency conversion
- [ ] Mobile app version
- [ ] Dark mode toggle
- [ ] Import from bank statements
- [ ] AI-powered insights

---

**Built with ❤️ using React, Flask, and modern web technologies**

Happy expense tracking! 💰✨
