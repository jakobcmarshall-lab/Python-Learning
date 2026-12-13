import os

filepath = r'C:\Users\Admin\OneDrive\Documents\Python-Learning\expression_task\expression.tsv'

def load_records(filepath):
    with open(filepath) as f:
        expression_lines = f.readlines()
    expression_data = []
    for line in expression_lines[1:]:
        gene, sample, condition, expr = line.strip().split('\t')
        expr = float(expr)
        expression_data.append((gene, sample, condition, expr))
    return expression_data

records = load_records(filepath)

def build(records):
    records_dict = {}
    for gene, sample, condition, expr in records:
        records_dict.setdefault(gene, {})[sample] = expr
    return records_dict

gene_sample_expression_dict = build(records)

def get_expression(gene_sample_expression_dict, gene, sample):
    inner = gene_sample_expression_dict.get(gene, {})
    expr = inner.get(sample, None)
    return expr

def totals(gene_sample_expression_dict):
    expressions_total_dict = {}
    for gene, samples in gene_sample_expression_dict.items():
        summed_expr = round((sum(samples.values())), 2)
        expressions_total_dict[gene] = summed_expr
    return expressions_total_dict

def mean_by_condition(records):
    collected = {}
    for gene, sample, condition, expr in records:
        inner = collected.setdefault(gene, {})
        inner.setdefault(condition, []).append(expr)
    result = {}
    for gene, conditions in collected.items():
        result[gene] = {}
        for condition, values in conditions.items():
            result[gene][condition] = round(sum(values) / len(values), 2)
    return result

mbc = mean_by_condition(records)

def induced(mbc):
    mbc_x3 = {}
    for gene, means in mbc.items():
        if means['infected'] > (3 * means['control']):
            mbc_x3[gene] = means
    return mbc_x3

def flatten(genes_sample_expression_dict):
    flattened_tuples = []
    for gene, samples in genes_sample_expression_dict.items():
        for sample, expression in sample.items():
            flattened_tuples.append((gene, samples, expression))
    return flattened_tuples

def invert(genes_sample_expression_dict):
    inverted_dict = {}
    for genes, samples in genes_sample_expression_dict.items():
        for sample, expression in samples.items():
            inner = inverted_dict.setdefault(sample, {})
            inner[genes] = expression
    return inverted_dict

inv = invert(gene_sample_expression_dict)
print(len(inv))
print(len(inv['S01']))
print(inv['S01']['MX1'])













  


        
        





