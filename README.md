# Backend - Equipment Rental System

A Python backend application for managing equipment rentals, built with FastAPI.

## Features

- **Authentication**: User authentication and authorization
- **Equipment Management**: Create, read, update, and delete equipment listings
- **Rentals**: Manage rental bookings and reservations
- **Payments**: Handle payment processing and tracking
- **Database**: SQLAlchemy ORM with database models

## Project Structure

```
.
├── app/
│   ├── main.py              # Application entry point
│   ├── models/
│   │   └── models.py        # Database models
│   ├── routers/
│   │   ├── auth.py          # Authentication routes
│   │   ├── equipment.py     # Equipment management routes
│   │   ├── payments.py      # Payment processing routes
│   │   └── rentals.py       # Rental management routes
│   └── schemas/
│       └── schema.py        # Pydantic schemas for validation
├── database.py              # Database configuration
├── requirements.txt         # Python dependencies
└── .gitignore              # Git ignore rules
```

## Prerequisites

- Python 3.8+
- pip (Python package manager)
- Virtual environment (optional but recommended)

## Installation

1. **Clone the repository**:
```bash
git clone <repository-url>
cd BACK-END
```

2. **Create and activate a virtual environment**:
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**:
```bash
pip install -r requirements.txt
```

## Configuration

1. **Create a `.env` file** in the root directory:
```
DATABASE_URL=sqlite:///./test.db
SECRET_KEY=your-secret-key-here
```

2. **Update `database.py`** with your database configuration if needed.

## Running the Application

**Start the development server**:
```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

- API Documentation: `http://localhost:8000/docs` (Swagger UI)
- Alternative Docs: `http://localhost:8000/redoc` (ReDoc)

## API Endpoints

### Authentication
- `POST /auth/login` - User login
- `POST /auth/register` - User registration
- `POST /auth/logout` - User logout

### Equipment
- `GET /equipment` - List all equipment
- `POST /equipment` - Create new equipment
- `GET /equipment/{id}` - Get equipment details
- `PUT /equipment/{id}` - Update equipment
- `DELETE /equipment/{id}` - Delete equipment

### Rentals
- `GET /rentals` - List all rentals
- `POST /rentals` - Create new rental
- `GET /rentals/{id}` - Get rental details
- `PUT /rentals/{id}` - Update rental
- `DELETE /rentals/{id}` - Cancel rental

### Payments
- `GET /payments` - List all payments
- `POST /payments` - Process payment
- `GET /payments/{id}` - Get payment details

## Development

### Running Tests
```bash
pytest
```

### Code Formatting
```bash
black .
```

### Linting
```bash
flake8
```

## Troubleshooting

- **Port already in use**: Change the port with `uvicorn app.main:app --reload --port 8001`
- **Database errors**: Ensure database URL is correctly configured in `.env`
- **Import errors**: Make sure all dependencies are installed with `pip install -r requirements.txt`

## Contributing

1. Create a feature branch
2. Make your changes
3. Commit with descriptive messages
4. Push to the repository
5. Create a pull request

## License

This project is licensed under the MIT License.

## Support

For issues or questions, please create an issue in the repository.
