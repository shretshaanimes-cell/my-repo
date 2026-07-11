# Odoo 19 Windows Native Installation

For users who prefer not to use Docker.

## Prerequisites

- Windows 10/11
- Git installed: https://git-scm.com/download/win
- Python 3.8+ installed: https://www.python.org/downloads/

## Installation Steps

### Step 1: Download Odoo 19 Installer

1. Go to: https://www.odoo.com/en_US/download
2. Download **Windows (exe installer)** for Odoo 19
3. Run the installer and complete setup

### Step 2: Clone Your Repository

```cmd
git clone https://github.com/shretshaanimes-cell/my-repo.git C:\odoo_modules
cd C:\odoo_modules
```

### Step 3: Copy Module to Addons

```cmd
xcopy "C:\odoo_modules\employee_custom" "C:\Program Files\Odoo\addons\employee_custom" /E /I
```

### Step 4: Create Fresh Database

```cmd
cd "C:\Program Files\Odoo\server"
python odoo-bin -d odoo_fresh -i base,hr --stop-after-init
```

### Step 5: Install Custom Module

```cmd
python odoo-bin -d odoo_fresh -u employee_custom --stop-after-init
```

### Step 6: Start Odoo

```cmd
python odoo-bin -d odoo_fresh
```

### Step 7: Access in Browser

Open: http://localhost:8069

**Login:**
- Database: `odoo_fresh`
- Email: `admin`
- Password: `admin`

---

## Troubleshooting

### Module not showing

1. Clear Odoo cache:
   ```cmd
   rmdir /s "%APPDATA%\OpenERP S.A.\Odoo"
   ```

2. Restart Odoo

3. Update Apps List in Odoo UI

### Database already exists

Use different database name:
```cmd
python odoo-bin -d odoo_fresh_v2 -i base,hr --stop-after-init
```

### Python/Git not found

Ensure they are installed and added to PATH:

```cmd
python --version
git --version
```

---

## See Also

- For Docker setup: See `DOCKER_SETUP.md`
- For database setup: See `DATABASE_SETUP.md`
