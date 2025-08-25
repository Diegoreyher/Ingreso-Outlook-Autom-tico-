# 📧 Automatización de Extracción de Códigos de Seguridad (Outlook – Mercado Libre)

Este proyecto automatiza el proceso de ingreso a **Outlook Web** y la búsqueda de correos provenientes de **Mercado Libre** que contienen códigos de seguridad de 6 dígitos.  
El objetivo es **agilizar la recuperación del código** para integrarlo en procesos automatizados de scraping y autenticación.

---

## 🚀 Funcionalidades

- Automatiza el **login en Outlook Web** con Selenium.  
- Localiza correos de **Mercado Libre** que contengan el texto `"código de seguridad"`.  
- Extrae automáticamente el **código de 6 dígitos** del cuerpo del correo.  
- Simula tiempos de espera humanos con `random.uniform` para reducir bloqueos.  
- Imprime en consola el código extraído.  

---

## 📌 Ejemplo de salida  

```bash
📩 Abriendo correo...
✅ Código extraído: 123456
