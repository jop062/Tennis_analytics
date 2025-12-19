# -------------------------------
# College Tennis Performance Analyzer
# -------------------------------

def analyze_matches(matches, improvement_threshold):
    """
    Procedure that analyzes match data and prints a summary.
    - matches: list of dictionaries (each match's performance data)
    - improvement_threshold: float percentage to determine strong performance
    """

    total_serves = 0
    total_aces = 0
    total_errors = 0

    # Finite loop over the list of matches
    for match in matches:
        total_serves += match["serves"]
        total_aces += match["aces"]
        total_errors += match["errors"]

    ace_rate = (total_aces / total_serves) * 100

    # Selection statement
    if ace_rate >= improvement_threshold:
        performance = "EXCELLENT serving performance!"
    elif ace_rate >= improvement_threshold - 5:
        performance = "SOLID serving, but more consistency could help."
    else:
        performance = "NEEDS IMPROVEMENT — focus on serve accuracy."

    # Output results
    print("\n===== Season Analysis =====")
    print(f"Total Matches: {len(matches)}")
    print(f"Total Serves: {total_serves}")
    print(f"Total Aces: {total_aces}")
    print(f"Total Errors: {total_errors}")
    print(f"Ace Rate: {ace_rate:.2f}%")
    print("Evaluation:", performance)

    # Save to a file
    with open("tennis_summary.txt", "w") as file:
        file.write("===== Season Tennis Analysis =====\n")
        file.write(f"Total Matches: {len(matches)}\n")
        file.write(f"Total Serves: {total_serves}\n")
        file.write(f"Total Aces: {total_aces}\n")
        file.write(f"Total Errors: {total_errors}\n")
        file.write(f"Ace Rate: {ace_rate:.2f}%\n")
        file.write("Evaluation: " + performance + "\n")

    print("\n📄 Results saved to 'tennis_summary.txt'")


# -------------------------------
# MAIN PROGRAM
# -------------------------------

print("🏆 College Tennis Performance Analyzer")

match_list = []  # IMPORTANT list for storing match data

num_matches = int(input("How many matches would you like to enter? "))

# Collect user data
for i in range(num_matches):
    print(f"\nEnter stats for Match #{i + 1}")

    serves = int(input("Total serves: "))
    aces = int(input("Aces: "))
    errors = int(input("Double faults or serve errors: "))

    # Store each match as a dictionary in the list
    match_data = {
        "serves": serves,
        "aces": aces,
        "errors": errors
    }

    match_list.append(match_data)

# User controls difficulty of evaluation
threshold = float(input("\nEnter ace-rate percentage threshold for excellence: "))

# Procedure call (meaningfully contributes to program functionality)
analyze_matches(match_list, threshold)
