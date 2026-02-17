
from typing import Dict, Any, List

def summarize_text_to_100_chars_tool(input_text: str) -> Dict[str, Any]:
    """
    Description:
        Condense or summarize the input text to ensure the output is less than or equal to 100 characters.
        The function applies a simple summarization by preserving the main idea (first and last sentence if possible),
        and if the result still exceeds 100 characters, it truncates the text to exactly 100 characters.
    
    Logic:
        1. Validate that input_text is a string.
        2. If input_text length is less than or equal to 100, return as-is.
        3. Attempt to summarize the text:
            a. Split input into sentences.
            b. If multiple sentences, join the first and last sentence, and check if <=100 chars.
            c. If still longer, use the first sentence.
            d. If still longer, truncate to 100 characters.
        4. If after summarization, result exceeds 100 characters, truncate to exactly 100 characters.
        5. Return the condensed or truncated text as 'summarized_text'.

    Inputs:
        input_text (str): Arbitrary user input text, to be condensed or summarized.

    Outputs:
        summarized_text (str): The condensed or truncated text, guaranteed not to exceed 100 characters.

    When to use:
        Use whenever there is a need to condense arbitrary input text to a compact form, 
        not exceeding 100 characters (e.g., for SMS, notifications, UI constraints).
    """
    if not isinstance(input_text, str):
        raise ValueError("input_text must be a string.")

    text = input_text.strip()
    if len(text) <= 100:
        return {"summarized_text": text}

    # Sentence-based summarization
    import re
    sentences = re.split(r'(?<=[.?!])\s+', text)
    if len(sentences) > 1:
        # Try first and last sentence
        summarized = (sentences[0] + ' ' + sentences[-1]).strip()
        if len(summarized) <= 100:
            return {"summarized_text": summarized}
        # Try only first sentence
        summarized = sentences[0].strip()
        if len(summarized) <= 100:
            return {"summarized_text": summarized}
        # If still too long, truncate first sentence
        summarized = summarized[:100]
        return {"summarized_text": summarized}
    else:
        # Single sentence or no punctuation, truncate
        summarized = text[:100]
        return {"summarized_text": summarized}
