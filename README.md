# AI-Powered LinkedIn Post Generator

A LangChain agent that generates a professional LinkedIn post from a user-provided
topic and language. It classifies the topic and routes it to the right writer.

## Files

- `linkedin_post_generator.py` - the agent and the two demo examples
- `requirements.txt` - the packages to install
- `.env.example` - template for your API key

## Workflow

1. The user provides a topic and a language.
2. A classifier chain labels the topic as `Tech` or `General`.
3. A router hands the request to the matching writer (conditional handover).
4. The chosen writer generates the final post in the selected language.

## Routing logic

- The classifier returns one word: `Tech` or `General`.
- `RunnableBranch` reads that label:
  - if it contains `tech`, the Tech Writer agent writes the post,
  - otherwise the General Writer agent writes it.

## Output rules

Every post is 2 to 4 short paragraphs, keeps a professional and engaging tone,
is written in the selected language, and ends with a thoughtful question or a
call to action.

## Setup

1. Install the packages:

   ```
   pip install -r requirements.txt
   ```

2. Get a free API key from https://console.groq.com

3. Copy `.env.example` to `.env` and put your key in it:

   ```
   GROQ_API_KEY=your-groq-api-key-here
   ```

## How to run

```
python linkedin_post_generator.py
```

It runs the two examples and prints the routing and the posts. Use
`generate_post(topic, language)` to try your own topics.

## Examples

- Tech topic in English: "AI in Healthcare"
- General topic in Bengali: "Work-Life Balance"

## Demo video

Record the 2 to 3 minute demo by running the script and showing the inputs,
the printed classification (the routing), and the final post for both examples.
