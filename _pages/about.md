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

<section class="lab-section" aria-labelledby="research-heading">
  <h2 id="research-heading">Research</h2>
  <p>SETH Lab focuses on designing and evaluating technologies that enhance and assess empathy. We explore innovation and gamification in immersive technologies to bring more empathy, connection, and meaning to human lives.</p>
  <p>Our research spans Human-Computer Interaction (HCI), interaction design, virtual and mixed reality (VR/XR), educational technologies, social-emotional learning (SEL), and artificial intelligence (AI).</p>
  <p>Led by Dr. Ekaterina Muravevskaia at Indiana University Indianapolis, we collaborate with researchers at Amrita University, the University of Michigan, Virginia Tech, and Marist University.</p>
</section>

<section class="lab-section" aria-labelledby="featured-heading">
  <div class="lab-section__heading"><h2 id="featured-heading">Featured Projects</h2><a href="{{ '/projects/' | relative_url }}">All projects</a></div>
  {% assign featured = site.projects | where: 'featured', true | sort: 'featured_order' %}
  <div class="lab-project-list lab-project-list--featured">
    {% for project in featured limit:3 %}{% include lab/project-item.html project=project %}{% endfor %}
  </div>
  <p class="lab-cta">
    <a class="lab-cta__button" href="{{ '/projects/' | relative_url }}">Explore our work</a>
    <a class="lab-cta__button lab-cta__button--secondary" href="{{ '/team/#work-with-us' | relative_url }}">Join our research</a>
  </p>
</section>

<section class="lab-section lab-stats" aria-label="Lab at a glance">
  {% assign active_projects = site.projects | where: 'status', 'Active' %}
  <div class="lab-stat"><span class="lab-stat__number">{{ site.publications.size }}</span><span class="lab-stat__label">Publications</span></div>
  <div class="lab-stat"><span class="lab-stat__number">{{ active_projects.size }}</span><span class="lab-stat__label">Ongoing projects</span></div>
  <div class="lab-stat"><span class="lab-stat__number">4</span><span class="lab-stat__label">University collaborations</span></div>
</section>

<section class="lab-section" aria-labelledby="director-heading">
  <h2 id="director-heading">Lab Director</h2>
  {% assign director = site.data.team | where: 'group', 'Principal Investigator' | first %}
  <div class="lab-director">
    <img class="lab-director__photo" src="{{ director.avatar | relative_url }}" alt="Portrait of {{ director.name | escape }}" width="160" height="160" loading="lazy">
    <div>
      <h3 class="lab-director__name"><a href="{{ '/team/#ekaterina-muravevskaia' | relative_url }}">{{ director.name | escape }}</a></h3>
      <p>{{ director.bio | escape }}</p>
    </div>
  </div>
</section>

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
