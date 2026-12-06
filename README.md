# Requisitos – Libreta de Redención (Región Militar N° 8)

Sitio estático con los requisitos y los formularios descargables.

## Estructura
```
index.html                 Página pública (checklist guardado en el navegador)
img/                       Escudo de Bolivia y logo del Ministerio de Defensa
documentos/                Formulario original íntegro (.docx) y su .pdf
qr.png / qr.svg            QR permanente hacia la página
generar_qr.py              Regenera el QR si cambia la URL
```

## Publicar
1. Subir este repositorio a GitHub.
2. En Vercel: **Add New → Project → Import** el repositorio (Framework: *Other*, sin build).
3. Copiar la URL final (ej. `https://libreta-redencion.vercel.app`).
4. Si la URL es distinta a la del QR actual:
   ```
   pip install qrcode pillow
   python generar_qr.py https://TU-URL.vercel.app
   git add qr.* && git commit -m "QR con URL final" && git push
   ```

## Por qué el QR no caduca
El QR solo contiene el texto de la URL; no depende de ningún servicio externo.
Mientras el proyecto exista en Vercel con la misma URL, el QR funciona siempre.
Para actualizar requisitos o formularios basta con reemplazar los archivos y hacer `git push`:
**el QR impreso sigue siendo el mismo.**
