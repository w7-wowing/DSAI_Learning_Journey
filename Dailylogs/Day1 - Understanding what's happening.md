# Notes 
1. Find the online course from: https://www.deeplearning.ai/courses
2. Terminologies: 
  * LLM -- Large Language Model 
     * "Base" predicts the next word based on the text training data
     * "Instruction Tuned" tries to follow instructions, trained from base LLM to be helpful
  * API -- Application Programming Interface （他人写好的代码程序，提供给你用）
  * Delimiters -- Clear punctuation separates specific pieces of text from the rest of the prompt
     * ''' or “”“ or --- or <> or <tag> </tag> 
     * 作用是区分text与instructions，防止prompt injection
  * Give clear prompts: ask for structured output; if else conditions; give successful examples of given tasks
  * Give time to think: specify steps or format; ask it to give solution before conclusion(思考过程）
  * Model may give hallucination (sounds plausible but not true), ask it to first find relevant information before answering. 
