# 🐳 Docker Secret Demo - Web App dengan Redis

Aplikasi web Flask yang terintegrasi dengan Redis menggunakan Docker Secret untuk keamanan password, mendukung deployment dengan Docker Compose dan Docker Swarm.

## 📋 Features

- ✅ **Flask Web Application** dengan form input dan display data
- ✅ **Redis Integration** untuk persistent data storage  
- ✅ **Docker Secret** untuk keamanan password Redis
- ✅ **Docker Compose** untuk development environment
- ✅ **Docker Swarm** untuk production deployment
- ✅ **Load Balancing** dengan multiple webapp replicas
- ✅ **Auto-scaling** dan **Rolling Updates**

## 🛠️ Tech Stack

- **Backend**: Python Flask
- **Database**: Redis
- **Containerization**: Docker & Docker Compose
- **Orchestration**: Docker Swarm
- **Security**: Docker Secrets

## 🚀 Quick Start

### Prerequisites
- Docker Desktop terinstall
- Git terinstall
- VS Code (optional)

### 1. Clone Repository
```bash
git clone https://github.com/YOUR_USERNAME/docker-redis-webapp.git
cd docker-redis-webapp
2. Development dengan Docker Compose
bash# Buat file secret
echo "mySecureRedisPassword123!" > redis_password.txt

# Build dan jalankan
docker-compose up --build

# Akses aplikasi
http://localhost:5000
3. Production dengan Docker Swarm
bash# Initialize swarm
docker swarm init

# Buat secret
docker secret create redis_password redis_password.txt

# Build image
docker build -t webapp:latest .

# Deploy stack
docker stack deploy -c docker-stack.yml myapp

# Monitor services
docker service ls
📱 Usage
Web Interface

Buka browser ke http://localhost:5000
Masukkan pesan di form input
Klik "Tambah Pesan" untuk menyimpan ke Redis
Lihat daftar pesan yang tersimpan
Gunakan "Hapus Semua Pesan" untuk clear data

Redis CLI Access
bash# Docker Compose
docker-compose exec redis redis-cli -a mySecureRedisPassword123!

# Docker Swarm
docker exec $(docker ps -q -f name=myapp_redis) redis-cli -a mySecureRedisPassword123!

# Commands
redis> keys *
redis> lrange messages 0 -1
redis> llen messages
🔐 Security Features
Docker Secrets

Password Redis disimpan sebagai Docker Secret
Secret encrypted at rest dan in transit
Secret tidak terexpose di environment variables
Support untuk secret rotation tanpa downtime

Access Control

Redis protected dengan password
Network isolation menggunakan Docker networks
Container running dengan non-root user

📊 Architecture
┌─────────────────┐
│   Load Balancer │
│   (Docker Swarm)│
└─────────┬───────┘
          │
    ┌─────▼─────┐
    │  WebApp   │◄─────┐
    │ (Flask)   │      │
    └─────┬─────┘      │ Docker Secret
          │            │ (Redis Password)
    ┌─────▼─────┐      │
    │   Redis   │◄─────┘
    │ (Database)│
    └───────────┘
🔄 Scaling & Updates
Manual Scaling
bash# Scale webapp replicas
docker service scale myapp_webapp=5

# Monitor scaling
docker service ps myapp_webapp
Rolling Updates
bash# Update image
docker build -t webapp:v2 .

# Rolling update
docker service update --image webapp:v2 myapp_webapp
🧪 Testing
Application Testing
bash# Health check endpoint
curl http://localhost:5000/health

# Add test data
curl -X POST -d "message=Test" http://localhost:5000/add
Redis Testing
bash# Connection test
docker exec $(docker ps -q -f name=redis) redis-cli -a PASSWORD ping

# Data verification
docker exec $(docker ps -q -f name=redis) redis-cli -a PASSWORD lrange messages 0 -1
📁 Project Structure
├── app.py                 # Flask web application
├── requirements.txt       # Python dependencies
├── Dockerfile            # Container image definition
├── docker-compose.yml    # Development orchestration
├── docker-stack.yml      # Production Swarm deployment
├── .gitignore           # Git ignore rules
├── README.md            # Project documentation
└── templates/
    └── index.html       # Web UI template
🐛 Troubleshooting
Common Issues
1. Redis Connection Failed
bash# Check Redis container
docker ps | grep redis

# Check logs
docker-compose logs redis
2. Secret Not Found
bash# List secrets
docker secret ls

# Recreate secret
echo "password" | docker secret create redis_password -
3. Port Already in Use
bash# Stop existing containers
docker-compose down
docker stack rm myapp
Debug Commands
bash# Container logs
docker-compose logs -f webapp
docker service logs myapp_webapp -f

# Container shell access
docker-compose exec webapp bash
docker exec -it CONTAINER_ID sh

# Network connectivity
docker network ls
docker network inspect NETWORK_NAME
🤝 Contributing

Fork the repository
Create feature branch (git checkout -b feature/amazing-feature)
Commit changes (git commit -m 'Add amazing feature')
Push to branch (git push origin feature/amazing-feature)
Open Pull Request

📄 License
This project is licensed under the MIT License - see the LICENSE file for details.
👨‍💻 Author
[Rakhandhiya Fasya Albana]

GitHub: @Rakhandhiyafa
Email: rakhandhiya.7@gmail.com

🙏 Acknowledgments

Docker Documentation
Redis Official Documentation
Flask Framework
Docker Swarm Best Practices


⭐ Star this repo if you found it helpful!
