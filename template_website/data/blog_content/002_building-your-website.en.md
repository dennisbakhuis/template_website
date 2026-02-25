---
title: "Building Your Website Step by Step"
slug: "building-your-website"
summary: "A comprehensive guide to building and extending your website. Learn about adding pages, creating components, and managing multi-language content."
author: "YourBrand Team"
date: "2025-02-01"
thumbnail: "thumbnail.svg"
thumbnail_alt: "Building your website illustration"
tags: ["development", "guide", "components"]
category: "Development"
---

# Building Your Website Step by Step

Now that you have your template set up, it is time to start building out your website. This guide covers the key concepts you need to understand to effectively extend and customize your site.

## Adding New Pages

Creating a new page is straightforward. Each page lives in its own module within the pages directory. You will create a page composition function that assembles the header, content sections, and footer. Then register the route in the main application file with the appropriate language prefixes.

The multi-language system automatically handles route generation for each supported language. Simply provide translations for your page titles and descriptions, and the template takes care of the rest, including SEO meta tags and hreflang attributes.

## Creating Components

The component system follows a composable pattern where small, focused components combine into larger sections and pages. When building new components, always reference the theme constants for colors, fonts, and spacing to maintain visual consistency.

Responsive design is built into every component through the breakpoint array system. Values are specified as four-element arrays corresponding to mobile, small, medium, and large screen sizes, ensuring your content adapts gracefully to any device.

## Managing Content

For blog posts, simply create markdown files with YAML frontmatter in the blog content directory. The blog service automatically loads and parses these files at startup, making it easy to add new content without touching any code. Each post needs translations in each supported language.
