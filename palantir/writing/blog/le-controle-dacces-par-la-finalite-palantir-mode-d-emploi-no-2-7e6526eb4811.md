---
title: "Le contrôle d’accès par la finalité (Palantir Mode d’Emploi, No.2)"
subtitle: "not shown on the page"
author: "Palantir"
source_url: "https://blog.palantir.com/le-contrôle-daccès-par-la-finalité-palantir-mode-d-emploi-no-2-7e6526eb4811"
publisher: "Palantir Blog (blog.palantir.com, Medium)"
kind: "blog"
date_published: "2022-09-07"
date_copied: "2026-12-05"
content_type: "medium article html -> markdown"
raw_sha256: "dcf067e86b5c9afea56ca54f75dc81a7bc423f6658a2f0676c6590be0bb8523f"
raw_url: "https://medium.com/palantir/le-contr%C3%B4le-dacc%C3%A8s-par-la-finalit%C3%A9-palantir-mode-d-emploi-no-2-7e6526eb4811"
extractor: "tools/pages.py blog 3e62f1862444553a17857fd7c0545e6b8c928c605b67c3b5015aa6e30f27f729"
authenticity: "post of the Medium publication at blog.palantir.com, read from the post's URL"
use_restriction: "none"
notes: "The post's title, subtitle, author line and date as published, then its body; Medium's header, clap, follow, share, sign-in, related posts and footer left out; images by URL. 2 embedded media element(s), empty in the page as served, are not in the copy."
---
# Le contrôle d’accès par la finalité (Palantir Mode d’Emploi, No.2)

Author: Palantir
Published: Sep 7, 2022

*(An English-language version of this post can be read* [*here*](https://blog.palantir.com/purpose-based-access-controls-at-palantir-f419faa400b3)*.)*

*Note de l’éditeur : il s’agit du second article de* [*Palantir*](https://www.palantir.com/) *Mode d’Emploi, une série qui explore une grande variété de sujets, y compris notre approche de la confidentialité, de la sécurité, de l’opérationnalisation de l’IA/ML et plus encore. Découvrez le* [*premier article*](https://medium.com/palantir/palantir-is-not-a-data-company-palantir-explained-1-a6fcf8b3e4cb) *pour en savoir plus sur le modèle commercial de Palantir.*

Le respect de la vie privée est un aspect fondamental de l’engagement de Palantir. Ce que recherchent nos clients est la convergence de systèmes souvent hétérogènes et de bases de données éparses dans un environnement intégrant des garanties fiables afin de réunir des parties aujourd’hui cloisonnées. Pour cela, il est impératif que l’accès à ces données soit étroitement contrôlé et suivi. Surtout lorsque des décisions critiques et parfois vitales sont à prendre à partir de ces données.

Ainsi, pour gérer la crise de la COVID-19, les organismes de santé ont dû rapidement rassembler les données issues de nombreux systèmes — programmes de tests, maisons de soins et hôpitaux — et donner à des milliers d’utilisateurs, personnels de santé comme chercheurs universitaires, l’accès à différents sous-ensembles de ces informations. C’est un défi de taille pour les équipes en charge de la gouvernance des données devant garantir et contrôler “qui“ a accès à ”quelle information“ et ”pourquoi“, parmi des milliers de jeux de données et des milliers d’utilisateurs.

Afin de protéger la vie privée des personnes concernées, les équipes en charge de la gouvernance des données doivent veiller à ce que les utilisateurs n’aient accès aux données sensibles ou personnelles, qu’à trois conditions : la nécessité, la proportionnalité et la légitimité. Ce défi croît de manière exponentielle avec l’ampleur de l’organisation. Plus le nombre de demandes d’accès augmente, plus le nombre de défaillances potentielles augmente. De plus, si les demandes d’accès ont été faites par téléphone, par courrier électronique ou même en personne, il devient alors extrêmement complexe de vérifier les décisions d’octroi d’accès. Ce contexte mouvant aux processus flottants, conduit trop souvent à une délégation de gestion des droits d’accès des équipes de gouvernance des données vers des collègues au profil plus techniques. Or cette délégation rend difficile le contrôle effectif par l’équipe de gouvernance des données, de la bonne implémentation de ses décisions. Juge et partie se confondant alors sein des équipes techniques, au risque d’une confusion préjudiciable pour le respect du cadre de bonne gouvernance des données.

Dans ce billet de blog, Palantir explique ses mécanismes de contrôles d’accès basés sur la finalité (*Purposes*). Cet outil unique au sein de Palantir Foundry est conçu pour aider concrètement les équipes de gouvernance des données à garantir le respect et l’intégrité de leur propre gouvernance.

![](https://miro.medium.com/v2/resize:fit:1400/1*aWkZaLw73-qXtoWnncVc_Q.png)

## **Les contrôles d’accès**

Palantir a créé un outil de contrôle d’accès basé sur la finalité afin de relever le défi de la complexité des droits d’accès et du respect du cadre légal en intriquant le processus de gouvernance des données au cœur du système de contrôle d’accès de la plateforme Palantir Foundry.

Lors de la conception de l’outil, Palantir avait trois objectifs :

- Structurer et clarifier les décisions relatives à l’accès aux données,
- Capitaliser le contexte décisionnel ayant conduit à donner ou refuser l’accès aux données afin de le mettre à la disposition des personnes qui en ont besoin,
- Créer des outils intuitifs pour les équipes non exclusivement techniques de gouvernance des données afin de garantir le respect des règles.

Ainsi, au lieu de demander l’accès à un jeux de données individuelles, un utilisateur demande l’accès à une finalité de traitement. La finalité est définie par les équipes de gouvernance des données, afin de contenir des données spécifiquement conçues pour aider l’utilisateur à atteindre son but — ni plus, ni moins. Chaque utilisateur doit faire une demande par finalité et n’a alors accès qu’aux données assignées à cette finalité.

Par ailleurs, l**es données ne doivent être traitées que conformément aux principes de nécessité, de proportionnalité et de limitation.** Les processus de gouvernance et d’approbation des données doivent être audités en permanence, même après avoir accordé accès à une finalité. Les administrateurs de données peuvent pour cela configurer des “points de contrôle”, sous la forme de pop-ups, afin d’informer les utilisateurs des restrictions applicables à l’utilisation des données et/ou exiger des accusés de réception de la part des utilisateurs, devant alors confirmer a priori la nécessité et la finalité du traitement avant d’effectuer des actions sensibles. Ces accusés de réception, outil de contrôles dynamique a priori doivent pouvoir être stockés et examinés à des fins d’audit pour contrôle a posteriori.

Lorsqu’elles accordent à un utilisateur l’accès aux données, les équipes de gouvernance des données doivent, en même temps, enregistrer la justification de leur décision. De même, les “administrateurs de données” doivent consigner une justification lorsqu’ils approuvent l’utilisation d’un ensemble de données pour une finalité. L’enregistrement de ces justifications incite les deux parties à examiner en permanence la nécessité, la proportionnalité et la légitimité de leurs décisions pour un contrôle a priori et a posteriori. Le résultat de cette évaluation est consigné dans la plateforme Foundry de Palantir, la mettant à disposition des équipes de gouvernance des données pour examen.

À tout moment, un auditeur peut comprendre non seulement qui a accès à quelles données, mais également pourquoi en y associant le contexte ayant présidé à cette décision.

## **Démonstration**

Découvrir comment un utilisateur peut demander un accès par finalité:

Regarder comment les administrateurs de données peuvent contrôler comment et pourquoi leurs données sont utilisées:

## **Pourquoi cela est-il avantageux**

Avec cette fonction finalité (*Purposes*), les responsables de la gouvernance peuvent comprendre rapidement et intuitivement l’utlisation de leurs données. La capitalisation du contexte ayant prévalu à l’accès aux données permet de comprendre pourquoi des décisions clés ont été prises. Fournir aux administrateurs non techniques de la gouvernance, des outils intuitifs leur permet ainsi d’accorder des accès et d’appliquer des contrôles par eux-mêmes, sans délégation aucune.

La division du traitement des données en finalités associée à l’attribution d’un administrateur/propriétaire pour chaque finalité renforce la responsabilité au sein de l’organisation tout en prévenant la formation de “zones d’ombre” échappant au contrôle des équipes en charge de la gouvernance. Car désormais le “pourquoi” une personne a accès à un ensemble de données spécifique devient évident, il devient également limpide de restreindre l’accès lorsque cela devient opportun.

Palantir a la conviction que de nombreuses organisations gagneraient à mettre en place un modèle d’accès basé sur la finalité.

Si vous souhaitez en savoir plus sur nos contrôles d’accès à des fins spécifiques, n’hésitez pas à nous contacter. Nous sommes heureux de pouvoir nous appuyer sur l’engagement d’experts en gouvernance des données, afin de rester à la pointe de l’ingénierie de la vie privée et des libertés civiles. Nous partagerons prochainement notre approche au service de la promotion de la vie privée, de la sécurité algorithmique et la sécurité sur nos plateformes.
