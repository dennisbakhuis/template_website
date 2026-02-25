---
title: "Uw website stap voor stap bouwen"
slug: "uw-website-bouwen"
summary: "Een uitgebreide handleiding voor het bouwen en uitbreiden van uw website. Leer over het toevoegen van pagina's, het maken van componenten en het beheren van meertalige content."
author: "YourBrand Team"
date: "2025-02-01"
thumbnail: "thumbnail.svg"
thumbnail_alt: "Uw website bouwen illustratie"
tags: ["ontwikkeling", "handleiding", "componenten"]
category: "Ontwikkeling"
---

# Uw website stap voor stap bouwen

Nu uw template is ingesteld, is het tijd om aan de slag te gaan met het bouwen van uw website. Deze handleiding behandelt de belangrijkste concepten die u moet begrijpen om uw site effectief uit te breiden en aan te passen.

## Nieuwe pagina's toevoegen

Het aanmaken van een nieuwe pagina is eenvoudig. Elke pagina bevindt zich in een eigen module binnen de pages directory. U maakt een paginacompositiefunctie die de header, contentsecties en footer samenstelt. Vervolgens registreert u de route in het hoofdapplicatiebestand met de juiste taalvoorvoegsels.

Het meertalige systeem genereert automatisch routes voor elke ondersteunde taal. Geef simpelweg vertalingen op voor uw paginatitels en beschrijvingen, en de template doet de rest, inclusief SEO-metatags en hreflang-attributen.

## Componenten maken

Het componentensysteem volgt een composable patroon waarbij kleine, gerichte componenten worden gecombineerd tot grotere secties en pagina's. Bij het bouwen van nieuwe componenten verwijst u altijd naar de themaconstanten voor kleuren, lettertypen en spatiëring om visuele consistentie te behouden.

Responsief ontwerp is ingebouwd in elk component via het breakpoint array systeem. Waarden worden opgegeven als arrays met vier elementen die overeenkomen met mobiel, klein, medium en groot schermformaat, zodat uw content zich elegant aanpast aan elk apparaat.

## Content beheren

Voor blogposts maakt u eenvoudig markdown-bestanden met YAML-frontmatter aan in de blog content directory. De blogservice laadt en parseert deze bestanden automatisch bij het opstarten, waardoor het eenvoudig is om nieuwe content toe te voegen zonder code aan te raken. Elke post heeft vertalingen nodig in elke ondersteunde taal.
