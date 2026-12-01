#!/bin/bash
# ssl/generate-dev-certs.sh
# Generates self-signed TLS certs for LOCAL DEVELOPMENT ONLY
# For production, use Let's Encrypt / Certbot:
#   certbot certonly --webroot -w /var/www/html -d your-domain.com
#   Then mount certs to: nginx/ssl/server.crt and nginx/ssl/server.key

set -e

CERT_DIR="$(dirname "$0")"

echo "Generating self-signed TLS certificate (dev only)..."

openssl req -x509 -nodes -days 365 \
  -newkey rsa:2048 \
  -keyout "$CERT_DIR/server.key" \
  -out "$CERT_DIR/server.crt" \
  -subj "/C=IN/ST=Maharashtra/L=Mumbai/O=GrievanceIQ/OU=IT/CN=localhost" \
  -addext "subjectAltName=DNS:localhost,IP:127.0.0.1"

echo "✓ Self-signed certificate generated:"
echo "  Certificate: $CERT_DIR/server.crt"
echo "  Private Key: $CERT_DIR/server.key"
echo ""
echo "⚠️  WARNING: Self-signed certs are for development only."
echo "   Use Let's Encrypt for production deployment."
