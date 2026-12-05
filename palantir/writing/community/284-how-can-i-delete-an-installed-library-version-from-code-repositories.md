---
title: "How can I delete an installed library version from code repositories?"
source_url: "https://community.palantir.com/t/284"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-30"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "110e9474b0cf99102225d40c1c47b4c0887397ec24d6bffff9a0534b1438cb64"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (6 of 6 regular posts); usernames omitted."
---
# How can I delete an installed library version from code repositories?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-30T09:40:35.974Z updated=2024-07-04T11:11:53.550Z -->

Hi All,

I have a problem I am facing:

- I tried to install Python 3.12 in my repository.

- However, after the installation, I started to get this error:

> Could not solve for environment specs

The following packages are incompatible

├─ python 3.12.3**  is requested and can be installed;

└─ transforms 1.1078.0  is not installable because it requires

└─ pyspark 3.4.1.28 , which requires

└─ python <3.11 , which conflicts with any installable versions previously reported.

The error is clear to me - (it is not possible to use 3.11>=). Now, I want to delete the installation request of Python 3.12, but there is no way to do it.

Could you please help me about this issue?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-30T09:45:00.204Z updated=2024-05-30T09:45:00.204Z -->

Hey @user, it is true that python transforms currently do not support python 3.11.

You can use the libraries tab on the left side of the code repository to chose a new python environment version to use.

This [guide](https://www.palantir.com/docs/foundry/transforms-python/use-python-libraries/)  shows what the libraries tab is supposed to look like.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-05-30T09:59:02.691Z updated=2024-05-30T09:59:02.691Z -->

Hi @user , thanks for the response!

Even though I change the version of the python library from the tab you mentioned, I still keep getting the same error.

How can I delete the library version of Python 3.12 from my repo?

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-05-30T12:53:04.776Z updated=2024-05-30T12:53:04.776Z -->

@user could you show what your **meta.yaml** file looks like?

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-05-31T15:55:17.370Z updated=2024-05-31T15:55:17.370Z -->

Here is my yaml file.

```
# If you need to modify the runtime requirements for your package,
# update the 'requirements.run' section in this file.

package:
  name: "{{ PACKAGE_NAME }}"
  version: "{{ PACKAGE_VERSION }}"

source:
  path: ../src

requirements:
  # Tools required to build the package. These packages are run on the build system and include
  # things such as revision control systems (Git, SVN) make tools (GNU make, Autotool, CMake) and
  # compilers (real cross, pseudo-cross, or native when not cross-compiling), and any source pre-processors.
  # https://docs.conda.io/projects/conda-build/en/latest/resources/define-metadata.html#build
  build:
    - setuptools

  # Packages required to run the package. These are the dependencies that are installed automatically
  # whenever the package is installed.
  # https://docs.conda.io/projects/conda-build/en/latest/resources/define-metadata.html#run
  run:
    - transforms {{ PYTHON_TRANSFORMS_VERSION }}
    - transforms-expectations
    - transforms-verbs
    - transforms-external-systems
    - transforms-media
    - aiohttp
    - python 3.10.3

build:
  script: python setup.py install --single-version-externally-managed --record=record.txt

```

Bottom-line: I tried to select another Python version from the libraries. Double-checked the yaml file. Refreshed the page. But still getting the same error.

The summary of the problem I am experiencing is:

“Users do not have visibility if bumping up a library version will break the environment resolution. And once it is bumped up, there is no straightforward way to roll-it back.”

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2024-06-29T19:05:39.353Z updated=2024-06-29T19:05:39.353Z -->

hey @user , it seems like removing the **python** string from the **build** block + stating the python patch version has caused some issue with parsing, this meta/yaml will fix your repository back to its normal state:

```
# If you need to modify the runtime requirements for your package,
# update the 'requirements.run' section in this file.

package:
  name: "{{ PACKAGE_NAME }}"
  version: "{{ PACKAGE_VERSION }}"

source:
  path: ../src

requirements:
  # Tools required to build the package. These packages are run on the build system and include
  # things such as revision control systems (Git, SVN) make tools (GNU make, Autotool, CMake) and
  # compilers (real cross, pseudo-cross, or native when not cross-compiling), and any source pre-processors.
  # https://docs.conda.io/projects/conda-build/en/latest/resources/define-metadata.html#build
  build:
    - python
    - setuptools

  # Packages required to run the package. These are the dependencies that are installed automatically
  # whenever the package is installed.
  # https://docs.conda.io/projects/conda-build/en/latest/resources/define-metadata.html#run
  run:
    - transforms {{ PYTHON_TRANSFORMS_VERSION }}
    - transforms-expectations
    - transforms-verbs
    - transforms-external-systems
    - transforms-media
    - aiohttp
    - python 3.10.*
build:
  script: python setup.py install --single-version-externally-managed --record=record.txt

```
