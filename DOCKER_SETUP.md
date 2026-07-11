# Odoo 19 Docker Setup

This repository includes Docker configuration for easy Odoo 19 setup with the Employee Custom module.

## Prerequisites

- **Docker Desktop** installed on your machine
  - Download: https://www.docker.com/products/docker-desktop
- **Git** installed

## Quick Start (3 Steps)

### Step 1: Clone Repository

```bash
git clone https://github.com/shretshaanimes-cell/my-repo.git
cd my-repo
```

### Step 2: Start Containers

```bash
docker-compose up -d
```

Wait 1-2 minutes for Odoo to initialize the database.

### Step 3: Access Odoo

Open your browser:
```
http://localhost:8069
```

**Login Credentials:**
- **Database**: `odoo_fresh`
- **Email**: `admin`
- **Password**: `admin`

---

## Available Commands

### Start Odoo
```bash
docker-compose up -d
```

### Stop Odoo
```bash
docker-compose down
```

### View Logs
```bash
docker-compose logs -f odoo
```

### View Database Logs
```bash
docker-compose logs -f db
```

### Restart Odoo
```bash
docker-compose restart odoo
```

### Install Additional Modules
```bash
docker-compose exec odoo odoo -d odoo_fresh -u module_name
```

### Access Database Shell
```bash
docker-compose exec db psql -U odoo -d odoo_fresh
```

---

## Configuration

### Change Database Name

Edit `docker-compose.yml`:

```yaml
command: odoo -d your_db_name -i base,hr,employee_custom ...
```

### Change Port

Edit `docker-compose.yml`:

```yaml
odoo:
  ports:
    - "8080:8069"  # Change first number to your desired port
```

### Change Admin Password

Edit `docker-compose.yml`:

```yaml
odoo:
  environment:
    - ODOO_ADMIN_PASSWORD=your_new_password
```

---

## Production Deployment

For production use:

```bash
docker-compose -f docker-compose.prod.yml up -d
```

⚠️ **Remember to:**
- Change all default passwords
- Use strong database password
- Set up SSL/HTTPS
- Configure backups

---

## Troubleshooting

### Odoo not starting

```bash
# Check logs
docker-compose logs odoo

# Restart containers
docker-compose down
docker-compose up -d
```

### Database connection error

```bash
# Ensure database is healthy
docker-compose logs db

# Restart database
docker-compose restart db
```

### Port already in use

```bash
# Change port in docker-compose.yml
ports:
  - "8070:8069"  # Use different port
```

### Clear everything and start fresh

```bash
docker-compose down -v
docker-compose up -d
```

---

## Module Features

The Employee Custom module adds:
- ✅ Employee ID Number
- ✅ Department Code
- ✅ Years of Experience
- ✅ Performance Rating (1-5)
- ✅ Skills
- ✅ Certifications
- ✅ Additional Notes

---

## Backup & Restore

### Backup Database

```bash
docker-compose exec db pg_dump -U odoo odoo_fresh > backup.sql
```

### Restore Database

```bash
docker-compose exec -T db psql -U odoo odoo_fresh < backup.sql
```

---

## Support

For issues:
1. Check Docker Desktop is running
2. Review logs: `docker-compose logs`
3. Ensure ports 5432 and 8069 are available
4. Rebuild containers: `docker-compose down && docker-compose up -d --build`
