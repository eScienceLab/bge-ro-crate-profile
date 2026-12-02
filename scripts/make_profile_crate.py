from rocratepcc import (
    Author,
    Example,
    License,
    Profile,
    RootDataEntity,
    Specification,
    TextualResource,
    UsedType,
)
from rocratepcc.py.main import Organization
from utils import validate_crate
import json
from arctrl.rocrate import LDNode


def load_types_from_context_file(context_file: str) -> list[UsedType]:
    with open(context_file, "r") as f:
        c = json.load(f)
        context = c.get("@context", None)
        if not context:
            raise ValueError('no "@context" found in input file')
        return [UsedType(iri=iri, name=key) for key, iri in context.items()]


# Version of the profile (semver if possible)
version = "0.2"
version_tag = "0.2"  # github tag

profile_dir = f"../{version}/"

# List all types which are used in this profile
types = [
    UsedType(iri="https://schema.org/CreativeWork", name="CreativeWork"),
    UsedType(iri="http://www.w3.org/ns/dx/prof/Profile", name="Profile"),
    *load_types_from_context_file(f"{profile_dir}/context.json"),
]

# List all authors of this profile
authors = [
    Author(orcid="0000-0002-0035-6475", name="Eli Chadwick"),
    Author(orcid="0000-0002-2036-8350", name="Nick Juty"),
    Author(orcid="0000-0003-2569-0768", name="Joana Pauperio"),
    Author(orcid="0000-0001-8293-4816", name="Tom Brown"),
    Author(orcid="0000-0001-9254-7318", name="Rutger Vos"),
]

# list funding projects or organizations
funders = [
    Organization(
        name="Biodiversity Genomics Europe", url="https://doi.org/10.3030/101059492"
    ),
    Organization(
        name="Biodiversity Genomics Europe plus",
        url="https://doi.org/10.3030/101289347",
    ),
]
# optional - set higher-level funders where relevant. For Horizon Europe projects this is the EU
eu = Organization(name="European Union", url="https://european-union.europa.eu/")
for f in funders:
    f.SetProperty("http://schema.org/funder", eu)

keywords = [
    "biodiversity",
    "genomics",
    "lab process",
    "life sciences",
    "bioinformatics",
]

# Identifier of the root data entity of the profile, if url not applicable then use "./"
id = f"https://w3id.org/ro/bg-crate/{version}"

# Name of the profile
name = "Biodiversity Genomics RO-Crate Profile"

# Description of the profile
description = "The aim of this profile is to provide a full description of the provenance of biodiversity genomics data. This means capturing and connecting the different steps of biodiversity genomics research, from sample collection and preservation through to genome assembly, annotation, and further analysis."

# License by which the profile is published
license_rde = License(
    iri="https://spdx.org/licenses/Apache-2.0", name="Apache License 2.0"
)
license_metadata = License(
    iri="https://spdx.org/licenses/CC0-1.0", name="Creative Commons Zero v1.0 Universal"
)

# List of the textual resources we use as specifications for this profile
specifications = [
    TextualResource(
        name="Biodiversity Genomics RO-Crate Profile description (Markdown)",
        file_path=f"https://github.com/eScienceLab/bge-ro-crate-profile/tree/{version_tag}/{version}/bge-profile.md",
        encoding_format="text/markdown",
    ),
    TextualResource(
        name="Biodiversity Genomics RO-Crate Profile description (HTML)",
        file_path=f"https://esciencelab.org.uk/bge-ro-crate-profile/{version}/bge-profile.html",
        encoding_format="text/html",
    ),
    TextualResource(
        name="Biodiversity Genomics RO-Crate Profile Context (JSON-LD)",
        file_path=f"https://esciencelab.org.uk/bge-ro-crate-profile/{version}/context.json",
        encoding_format="application/ld+json",
    ),
]

example_genome = [
    TextualResource(
        name="Genome example - Culex laticinctus (RO-Crate JSON-LD)",
        # description="Example genome assembly provenance for Culex laticinctus. For demo purposes only; may not represent the true provenance of this genome.",
        file_path=f"https://esciencelab.org.uk/bge-ro-crate-profile/{version}/example-bge-crate-genome/ro-crate-metadata.json",
        encoding_format="application/ld+json",
    ),
    TextualResource(
        name="Genome example - Culex laticinctus (RO-Crate HTML preview)",
        # description="Example genome assembly provenance for Culex laticinctus. For demo purposes only; may not represent the true provenance of this genome.",
        file_path=f"https://esciencelab.org.uk/bge-ro-crate-profile/{version}/example-bge-crate-genome/ro-crate-preview.html",
        encoding_format="text/html",
    ),
]
example_barcode = [
    TextualResource(
        name="Barcode example - BOLD Process ID MHMXN361-07 (RO-Crate JSON-LD)",
        # description="Example barcode provenance built using metadata retrieved from BOLD for the Process ID MHMXN361-07. For demo purposes only; may not represent the true provenance of this genome.",
        file_path=f"https://esciencelab.org.uk/bge-ro-crate-profile/{version}/example-bge-crate-barcode/ro-crate-metadata.json",
        encoding_format="application/ld+json",
    ),
    TextualResource(
        name="Barcode example - BOLD Process ID MHMXN361-07 (RO-Crate HTML preview)",
        # description="Example barcode provenance built using metadata retrieved from BOLD for the Process ID MHMXN361-07. For demo purposes only; may not represent the true provenance of this genome.",
        file_path=f"https://esciencelab.org.uk/bge-ro-crate-profile/{version}/example-bge-crate-barcode/ro-crate-preview.html",
        encoding_format="text/html",
    ),
]

# List of all the resource descriptors. Here, only the specification is given. Other possible types
resourceDescriptors = [
    Specification(specifications),
    Example(example_genome, id="#example-genome"),
    Example(example_barcode, id="#example-barcode"),
    # Guidance()
    # Constraint()
]

# The root data entity of the profile
rootEntity = RootDataEntity(
    id=id,
    name=name,
    description=description,
    license=license_rde,
    used_types=types,
    resource_descriptors=resourceDescriptors,
    authors=authors,
    keywords=keywords,
    version=version,
)

rootEntity.SetProperty("http://schema.org/funder", funders)

# Profile entity
profile = Profile(
    rootEntity, license=license_metadata, ro_crate_spec="https://w3id.org/ro/crate/1.3"
)

# Convert the profile to a JSON-LD string
string = profile.ToROCrateJsonString(spaces=2)

# override the base RO-Crate context version
# due to upstream weirdness in ROCratePCC
# can be removed when https://github.com/nfdi4plants/ROCratePCC/issues/4 is complete
string = string.replace(
    "https://w3id.org/ro/crate/1.2/context", "https://w3id.org/ro/crate/1.3/context"
)

# Write the string to a file "ro-crate-metadata.json"
with open(f"{profile_dir}/ro-crate-metadata.json", "w", encoding="utf-8") as f:
    f.write(string)

print("RO-Crate generated. Validating...")

validate_crate(profile_dir)
