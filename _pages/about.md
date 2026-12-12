---
layout: lab
title: "Home"
heading: "SETH Lab"
hide_title: true
description: "Studying Empathy, Technology, and (little) Humans"
banner_image: "/images/banner.png"
banner_width: 1164
banner_height: 388
banner_alt: "Crayon illustration of two people wearing VR headsets and reaching toward each other."
permalink: /
author_profile: false
redirect_from:
  - /about/
  - /about.html
---

<div class="lab-section lab-intro">
  <p>SETH Lab at Indiana University Indianapolis designs and evaluates technologies that enhance and assess empathy. Through immersive experiences and gamification, we explore how technology can help people understand emotions and connect with others.</p>
  <p>Our work spans human-computer interaction, interaction design, VR/XR, educational technologies, social-emotional learning, and AI. We collaborate with researchers at Amrita University, the University of Michigan, Virginia Tech, and Marist University.</p>
</div>

<section class="lab-section" aria-labelledby="news-heading">
  <h2 id="news-heading">News</h2>
  {% if site.data.news.size > 0 %}
  <ul class="lab-news">
    {% assign news = site.data.news | sort: 'date' | reverse %}
    {% for item in news limit:5 %}<li><time datetime="{{ item.date | date: '%Y-%m-%d' }}">{{ item.date | date: '%b %-d, %Y' }}</time><div>{{ item.text | markdownify }}</div></li>{% endfor %}
  </ul>
  {% else %}
    <p>News and updates will be posted here.</p>
  {% endif %}
</section>

<section class="lab-section" aria-labelledby="selected-publications-heading">
  <div class="lab-section__heading"><h2 id="selected-publications-heading">Selected Publications</h2><a href="{{ '/publications/' | relative_url }}">All publications</a></div>
  {% assign selected_publications = site.publications | where: 'selected', true | sort: 'year' | reverse %}
  {% for publication in selected_publications limit:3 %}{% include lab/publication-item.html publication=publication %}{% else %}<p>Selected publications will appear here.</p>{% endfor %}
</section>

{% assign featured = site.projects | where: 'featured', true | where_exp: 'project', "project.status != 'On Hold'" | sort: 'featured_order' %}
{% if featured.size > 0 %}
<section class="lab-section" aria-labelledby="featured-heading">
  <div class="lab-section__heading"><h2 id="featured-heading">Featured Projects</h2><a href="{{ '/projects/' | relative_url }}">All projects</a></div>
  <div class="lab-project-list lab-project-list--featured">
    {% for project in featured limit:3 %}{% include lab/project-item.html project=project image_only=true %}{% endfor %}
  </div>
</section>
{% endif %}
