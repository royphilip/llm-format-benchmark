import os
import csv

# --- Configuration ---
# Directory where the raw LLM outputs are stored.
# Expected structure: results/{model_name}/{format_type}/run_{i}.txt
RESULTS_DIR = 'results'
# The output file for the detailed, row-by-row evaluation.
OUTPUT_CSV_DETAILED = 'evaluation_results_detailed.csv'
# The output file for the summarized results, matching the blog post table.
OUTPUT_CSV_SUMMARY = 'evaluation_results_summary.csv'

# --- Evaluation Criteria ---
# A "Full Success" must meet all these criteria.
REQUIRED_START_PHRASE = "once upon a time in the enchanted forest"
REQUIRED_END_PHRASE = "and so, the adventure continued"
MIN_WORD_COUNT = 200
MAX_WORD_COUNT = 300

# The 13 key elements that must be included in the story.
# The script will check for the presence of each of these keywords.
REQUIRED_KEYWORDS = [
    # Names
    "elara", "thorne", "draven",
    # Traits
    "brave", "wise", "cunning",
    # Relationships
    "loyal", "mentor", "rival",
    # Items
    "magic bow", "enchanted staff", "fire sword",
    # Goal
    "hidden treasure"
]

def evaluate_story(text_content):
    """
    Evaluates a single story against the predefined criteria.

    Args:
        text_content (str): The raw text output from the LLM.

    Returns:
        dict: A dictionary containing the evaluation result, including:
              'success' (bool): True if all criteria are met, False otherwise.
              'errors' (list): A list of strings describing any criteria that failed.
    """
    errors = []

    # 1. Normalize text for consistent checking
    #    - Convert to lowercase
    #    - Replace common smart quotes with standard quotes
    normalized_text = text_content.lower().strip()
    normalized_text = normalized_text.replace('“', '"').replace('”', '"')
    normalized_text = normalized_text.replace('…', '...') # Standardize ellipsis

    # 2. Check Word Count
    word_count = len(normalized_text.split())
    if not (MIN_WORD_COUNT <= word_count <= MAX_WORD_COUNT):
        errors.append(f"Word count ({word_count}) not in range [{MIN_WORD_COUNT}-{MAX_WORD_COUNT}]")

    # 3. Check Start and End Phrases
    # We check for containment rather than exact start/end to allow for minor model quirks
    # like adding quotation marks around the whole story.
    if REQUIRED_START_PHRASE not in normalized_text:
        errors.append("Missing or incorrect start phrase")

    if REQUIRED_END_PHRASE not in normalized_text:
        errors.append("Missing or incorrect end phrase")

    # 4. Check for all required keywords
    for keyword in REQUIRED_KEYWORDS:
        if keyword not in normalized_text:
            errors.append(f"Missing keyword: '{keyword}'")

    # 5. Determine final success status
    is_success = len(errors) == 0
    
    return {
        'success': is_success,
        'errors': errors
    }

def main():
    """
    Main function to walk through the results directory, evaluate each file,
    and write the findings to CSV files.
    """
    print("Starting evaluation...")
    all_results = []

    # Walk through the directory structure: results/{model}/{format}/run_x.txt
    for root, dirs, files in os.walk(RESULTS_DIR):
        for filename in files:
            if filename.endswith(".txt"):
                # Extract metadata from the file path
                path_parts = root.split(os.sep)
                if len(path_parts) < 3:
                    continue # Skip files not in the expected subdirectory structure

                model_name = path_parts[-2]
                format_type = path_parts[-1]
                
                file_path = os.path.join(root, filename)
                
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                except Exception as e:
                    print(f"Error reading {file_path}: {e}")
                    continue

                result = evaluate_story(content)
                
                all_results.append({
                    'model': model_name,
                    'format': format_type,
                    'run_file': filename,
                    'success': result['success'],
                    'errors': ", ".join(result['errors'])
                })

    if not all_results:
        print("No result files found. Please check the 'RESULTS_DIR' path and directory structure.")
        return

    # --- Write Detailed CSV ---
    with open(OUTPUT_CSV_DETAILED, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['model', 'format', 'run_file', 'success', 'errors']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(all_results)
    print(f"Detailed evaluation complete. Results saved to '{OUTPUT_CSV_DETAILED}'")

    # --- Aggregate and Write Summary CSV ---
    summary = {}
    for res in all_results:
        key = (res['model'], res['format'])
        if key not in summary:
            summary[key] = {'success_count': 0, 'total_runs': 0}
        summary[key]['total_runs'] += 1
        if res['success']:
            summary[key]['success_count'] += 1

    summary_rows = []
    for (model, format_type), data in sorted(summary.items()):
        accuracy = (data['success_count'] / data['total_runs']) * 100 if data['total_runs'] > 0 else 0
        summary_rows.append({
            'LLM': model,
            'Format': format_type,
            'Runs': data['total_runs'],
            'Success': data['success_count'],
            'Accuracy Rate': f"{accuracy:.2f}%"
        })

    with open(OUTPUT_CSV_SUMMARY, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['LLM', 'Format', 'Runs', 'Success', 'Accuracy Rate']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(summary_rows)
    print(f"Summary evaluation complete. Results saved to '{OUTPUT_CSV_SUMMARY}'")


if __name__ == "__main__":
    main()