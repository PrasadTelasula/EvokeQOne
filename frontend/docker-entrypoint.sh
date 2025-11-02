#!/bin/sh
# Docker entrypoint script for runtime environment variable substitution

# Create runtime config file with environment variables
cat > /usr/share/nginx/html/config.js <<EOF
window.ENV = {
  VITE_API_BASE_URL: '${VITE_API_BASE_URL:-http://localhost:8000/api/v1}',
  VITE_APP_NAME: '${VITE_APP_NAME:-QA Team Portal}',
  VITE_FILE_UPLOAD_MAX_SIZE: '${VITE_FILE_UPLOAD_MAX_SIZE:-52428800}'
};
EOF

# Execute the main container command
exec "$@"
