import os
filepath = r'C:\Users\Admin\OneDrive\Documents\Python-Learning\surveys_task\surveys.tsv'

def load_records(filepath):
    with open(filepath) as f:
        survey_lines = f.readlines()
        survey_tuples = []
        for line in survey_lines[1:]:
            survey_id, site, habitat, species, count, temp_c, observer = line.strip().split('\t')
            count = int(count)
            temp_c = float(temp_c)
            survey_tuples.append((survey_id, site, habitat, species, count, temp_c, observer))
    return survey_tuples

records = load_records(filepath)

def survey_site(records):
    survey_site_dict = {}
    for survey_id, site, habitat, species, count, temp_c, observer in records:
        survey_site_dict[survey_id] = site
    return survey_site_dict

def mean_count_by_species(records):
    species_counts_acc = {}
    species_counts_means = {}
    for survey_id, site, habitat, species, count, temp_c, observer in records:
        species_counts_acc.setdefault(species, []).append(count)
    for species, counts in species_counts_acc.items():
        species_counts_means[species] = round(sum(counts) / len(counts), 2)
    return dict(sorted(species_counts_means.items()))

def records_per_site(records):
    records_site_dict = {}
    for survey_id, site, habitat, species, count, temp_c, observer in records:
        inner = records_site_dict.setdefault(site, {})
        inner[species] = inner.get(species, 0) + 1
    return records_site_dict

nested = records_per_site(records)

def counts_by_habitat(records):
    counts_by_hab = {}
    for survey_id, site, habitat, species, count, temp_c, observer in records:
        inner = counts_by_hab.setdefault(habitat, {})
        inner.setdefault(species, []).append(count)
    return counts_by_hab

def frequent(nested, n):
    freq_over_n_dict = {}
    for sites, species in nested.items():
        for specie, counts in species.items():
            if counts > n:
                inner = freq_over_n_dict.setdefault(sites, {})
                inner[specie] = counts
    return freq_over_n_dict

def habitats_used(records):
    habs_used = {}
    for survey_id, site, habitat, species, count, temp_c, observer in records:
        habs_used.setdefault((site, species), [])
        if habitat not in habs_used[(site, species)]:
            habs_used[(site, species)].append(habitat)
    for habs in habs_used.values():
        habs.sort()
    return habs_used

def surveys_by_species(records):
    surveys_by_species_dict = {}
    for survey_id, site, habitat, species, count, temp_c, observer in records:
        surveys_by_species_dict.setdefault(species, [])
        if survey_id not in surveys_by_species_dict[species]:
            surveys_by_species_dict[species].append(survey_id)
    return surveys_by_species_dict

result = surveys_by_species(records)

print(len(result))

print(result['Kingfisher'])

print(len(result['Robin']))

print(result['Robin'][:4])

print(len(result['Wren']))

    





















            







