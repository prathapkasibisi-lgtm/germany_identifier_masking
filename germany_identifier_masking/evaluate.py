from identifier_masking import contains_sensitive_data
from test_identifier_masking import CASES


def main():
    true_positive = 0
    true_negative = 0
    false_positive = 0
    false_negative = 0

    for text, expected in CASES:
        predicted = contains_sensitive_data(text)

        if predicted and expected:
            true_positive += 1
        elif not predicted and not expected:
            true_negative += 1
        elif predicted and not expected:
            false_positive += 1
        else:
            false_negative += 1

    total = len(CASES)
    accuracy = (true_positive + true_negative) / total
    precision = true_positive / (true_positive + false_positive) if true_positive + false_positive else 0
    recall = true_positive / (true_positive + false_negative) if true_positive + false_negative else 0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0

    print("Results for the 40 sample strings")
    print("---------------------------------")
    print(f"Correctly flagged personal-data examples: {true_positive}")
    print(f"Correctly left scientific examples alone: {true_negative}")
    print(f"Scientific examples flagged by mistake:   {false_positive}")
    print(f"Personal-data examples missed:            {false_negative}")
    print()
    print(f"Accuracy:  {accuracy:.2%}")
    print(f"Precision: {precision:.2%}")
    print(f"Recall:    {recall:.2%}")
    print(f"F1 score:  {f1:.2%}")


if __name__ == "__main__":
    main()
