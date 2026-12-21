
import textstat


def analyze_readability(text):

    if not text.strip():
        print("Error: Please enter valid text.")
        return

    print("\n" + "=" * 50)
    print("TEXT READABILITY ANALYSIS")
    print("=" * 50)

    print("Word Count:",
          textstat.lexicon_count(text))

    print("Sentence Count:",
          textstat.sentence_count(text))

    print("Syllable Count:",
          textstat.syllable_count(text))

    print("Flesch Reading Ease:",
          textstat.flesch_reading_ease(text))

    print("Flesch-Kincaid Grade:",
          textstat.flesch_kincaid_grade(text))

    print("Gunning Fog Index:",
          textstat.gunning_fog(text))

    print("SMOG Index:",
          textstat.smog_index(text))

    print("Coleman-Liau Index:",
          textstat.coleman_liau_index(text))

    print("Automated Readability Index:",
          textstat.automated_readability_index(text))

    print("Dale-Chall Score:",
          textstat.dale_chall_readability_score(text))

    print("Estimated Grade Level:",
          textstat.text_standard(text))

    print("=" * 50)


if __name__ == "__main__":

    user_text = input("Enter text for analysis: ")

    analyze_readability(user_text)
