FROM odoo:19.0

# Install additional Python dependencies if needed
RUN pip install --upgrade pip

# Copy custom modules
COPY ./employee_custom /mnt/extra-addons/employee_custom

# Set working directory
WORKDIR /mnt/extra-addons
