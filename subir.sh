#!/bin/bash
git add .
read -p "Qué cambio hiciste? (ej: subi foto de dragon): " mensaje
git commit -m "$mensaje"
git push
echo "¡Tu web de tatuajes se ha actualizado!"
