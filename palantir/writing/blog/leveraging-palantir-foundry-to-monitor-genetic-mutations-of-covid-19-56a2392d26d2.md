---
title: "Leveraging Palantir Foundry to Monitor COVID-19 Genetic Mutations"
subtitle: "not shown on the page"
author: "Palantir"
source_url: "https://blog.palantir.com/leveraging-palantir-foundry-to-monitor-genetic-mutations-of-covid-19-56a2392d26d2"
publisher: "Palantir Blog (blog.palantir.com, Medium)"
kind: "blog"
date_published: "2021-09-07"
date_copied: "2026-12-05"
content_type: "medium article html -> markdown"
raw_sha256: "f9e2e019cc95f54e3b689a1f300a2406d992db615088be0bd21f02817e0d11fc"
raw_url: "https://web.archive.org/web/20251116225729id_/https://blog.palantir.com/leveraging-palantir-foundry-to-monitor-genetic-mutations-of-covid-19-56a2392d26d2?gi=78de5cd4960f"
extractor: "tools/pages.py blog 3e62f1862444553a17857fd7c0545e6b8c928c605b67c3b5015aa6e30f27f729"
authenticity: "post of the Medium publication at blog.palantir.com, read from a Wayback Machine snapshot of the post's URL"
use_restriction: "none"
notes: "The post's title, subtitle, author line and date as published, then its body; Medium's header, clap, follow, share, sign-in, related posts and footer left out; images by URL."
---
# Leveraging Palantir Foundry to Monitor COVID-19 Genetic Mutations

Author: Palantir
Published: Sep 7, 2021

As the world continues to respond to the SARS-CoV-2 (COVID-19) pandemic, scientific institutions and public health officials worldwide are grappling with new genetic variants of the virus. Viruses, by their nature, are constantly changing, and the variants that evolve can have different characteristics. Some mutations make the virus more benign while others make it more transmissible (allowing the virus to spread quicker), more virulent (leading to more severe disease or higher mortality rates), or more resistant to the body’s defense system (evading the body’s normal defense systems, including vaccine-induced immunity). Therefore, it is crucial for scientists to sequence the genome of viruses isolated from patient samples to understand better the extent to which new COVID cases are the result of local transmission or are imported, and the pace at which the virus acquires new genetic mutations.

![](https://miro.medium.com/v2/resize:fit:2000/1*nUtVAWoFeuLKZ67XKFtdqg.jpeg)

## Sequencing in a Pandemic: Expedience and Clarity Matter

The discovery of new variants often takes place in laboratories with several sequencing machines that share data with bioinformaticians, whose analysis is performed in silos using high-performance computing (HPCs) environments in a non-distributed and non-scalable way. This process works well with low data volumes and batch processing. However, in a global pandemic, with the threat of more virulent or transmissible strains, scientific discovery requires greater transparency and more expedient collaboration. Scientists must be able to sequence as many samples as possible as quickly as possible. By tracking these new strains, scientists can ensure vaccines remain effective against newly evolving viruses and, when necessary, develop new vaccines. Their findings are crucial to inform appropriate public health action. It is imperative in such health crises for government and public health officials to draw on that variant data to make informed decisions, including actions that limit the spread of new variants.

## Using Palantir Foundry to Track Variants

At Palantir, we work with some of the world’s leading institutions to track COVID-19 variants by dealing with viral genomic data effectively. Our Foundry software helps scientists [manage complex data pipelines](https://blog.palantir.com/on-dataset-versioning-in-palantir-foundry-8f23de22cc4c) efficiently and securely, ensuring sensitive data is handled with the required controls. The full suite of Foundry benefits — data integration, code versioning, data versioning, data health, schedules, and more — is improving the process of tracking genetic variants. With Palantir Foundry, scientists make better use of their high-performance computing environment using the external compute module connector and have the flexibility to leverage cloud elasticity inside Foundry.

This blog post explores how genomic data is used to define the variants we often hear about in the news (i.e., the Delta variant), and what steps can be taken to better track these mutations. While genomic data can be represented in several different formats, we will focus on the most common: FASTA and FASTQ format files.

* * *

## Understanding Genomic Monitoring

Usually, when we think about genomic data, we think about gigantic strings with four characters (A, C, T, and G), gigabytes (or terabytes, or even petabytes) of data. Each character represents a single nucleotide that binds to its [base pair](https://www.genome.gov/genetics-glossary/Base-Pair) to make a double-stranded DNA through hydrogen bonding. The size of the string varies by organism; genome sizes of bacteriophages and viruses, for instance, range from about 2,000 base pairs to over 1 million base pairs, whereas human genomes contain over 3 billion base pairs [[1]](https://www.sciencedirect.com/topics/medicine-and-dentistry/genome-size). In bioinformatics, FASTA format files are text-based formats used to represent the nucleotide sequences that characterize genomes, essentially storing the string sequence.

In nature, virus genomes constantly mutate and evolve as they continue to divide and spread in host organisms. Efficiently tracking these changes — collecting, sequencing, and analyzing viral samples over time — helps bioinformaticians determine how genomes have deviated from their original sequence. Modern sequencing machines can’t read genomes from beginning to end; instead, they read strips of data, assign quality scores, and store the data in a FASTQ format file.

## Palantir Foundry Powers Genomic Data Accessibility and Conversion

Storing thousands or millions of FASTQ and FASTA format files and performing data analysis requires scalable infrastructure and protection. Foundry’s [dynamic scaling cloud-based architecture](https://blog.palantir.com/introducing-rubix-kubernetes-at-palantir-ab0ce16ea42e) enables efficient and secure processing and analysis of genomic data. Use cases include:

- Opening data in an Integrative Genome Viewer
- Further investigating the phylogenetic tree
- Performing variant calling

Foundry also enables conversion of FASTQ data into FASTA data by assembling the genome, whether assembled from scratch or with a reference.

Further, our robust [security](https://www.palantir.com/information-security/) and [data governance tooling](https://blog.palantir.com/data-protection-in-palantir-foundry-5ab9f346195) allow institutions to facilitate secure and timely collaboration between their researchers and other legitimate parties for whom this information is essential.

![](https://miro.medium.com/v2/resize:fit:1400/1*Pppwjn4QJbr8aWI51jy1ow.png)

*Palantir Foundry displaying notional genomic data*

## Foundry and the De Novo Assembly Approach

A genome can be assembled without knowing the likely sequence of DNA fragments from a ‘reference’ genome. Known as the ‘de novo assembly’ approach, it is performed in an HPC environment requiring significant compute power to execute. Traditionally, sequencers generate FASTQ format files, which are then transferred to HPC environments, where workflow languages are used to coordinate de novo assembly. This well established approach, on its own, has limitations; it doesn’t foster transparency, accountability, or automation. Such limitations, which are disadvantageous when looking for a fast and scalable solution during a pandemic, can be remedied with Foundry.

Foundry has demonstrated its value to scientists and bioinformaticians who use this approach by easing automation while encouraging collaboration, transparency, and accountability in biomedical data handling. Foundry’s external compute module connector leverages the popular workload management system [Slurm](https://slurm.schedmd.com/documentation.html) and other open-source tools to connect with high-performance computing nodes. By managing all the data and code versioning, while taking care of pipeline schedules validation and health checks, Foundry frees scientists and bioinformaticians from managing those processes. Instead, it focuses them on core genomic data analysis, research, and outcomes.

![](https://miro.medium.com/v2/resize:fit:1400/1*xAIt5YxYSbhqAcWgcO0dbA.jpeg)

## Foundry and Map-based Reference Genome Sequencing

In other cases, genomic sequences can be mapped to a reference strain when an organism’s fully sequenced genome in FASTA format is known. Typically accomplished in an HPC environment, scientists who run map-based reference genome sequencing using Foundry’s Genome Alignment Module have the added benefits of [cloud elasticity](https://blog.palantir.com/introducing-rubix-kubernetes-at-palantir-ab0ce16ea42e) to scale their pipeline in a fully automated way. This capability means that genomes can be aligned in a cluster of computing resources that can grow and shrink in size depending on demand without requiring additional pipeline changes. Palantir partners engaged in the COVID-19 response have highlighted the usefulness of such elasticity, particularly when there was a surge in need for viral genomic alignment to distinguish and track COVID-19 variants.

![](https://miro.medium.com/v2/resize:fit:1400/1*ZX2AHXj6-mr5uS7q0Ubvxg.jpeg)

*A schematic of the Genome Alignment Module that is available in Foundry, which runs leveraging spark distributed computing capabilities*

## Conclusion

With Foundry, our partners are able to optimize their current HPC environments using the external compute module connector and leverage the flexibility of cloud elasticity as needed. Partners also benefit from Foundry’s standard capabilities (Data Integration, Code Versioning, [Data Versioning](https://blog.palantir.com/on-dataset-versioning-in-palantir-foundry-8f23de22cc4c), Data Health, Schedules, etc.) that emphasize automation, collaboration, transparency, and accountability. By leveraging Data Integration capabilities, researchers are able to link genomic data to clinical outcomes. Foundry enablement frees scientists to focus on what is truly important to them: research and development. Ultimately, Foundry is well positioned to lead more agile and informed outbreak response, advancing scientific understanding of virus evolution and epidemiology.

## Authors

Breno Helfstein Moura, Palantir Software Engineer
Edgar Gomes de Araujo, Ph.D, Palantir Forward Deployed Engineer
Joel Markham, Palantir Forward Deployed Architect
Ignacio Perez Pozuelo, Ph.D, Palantir Deployment Strategist

## References

[1] Baillie, G.J., Galiano, M., Agapow, P.M., Myers, R., Chiam, R., Gall, A., … & Zambon, M. (2012). Evolutionary Dynamics of Local Pandemic H1N1/2009 Influenza Virus Lineages Revealed by Whole-genome Analysis. *Journal of Virology*, *86*(1), 11–18.
[2] Lauring, A.S., & Hodcroft, E.B. (2021). Genetic Variants of SARS-CoV-2 — What Do They Mean? *JAMA*, *325*(6), 529–531.
