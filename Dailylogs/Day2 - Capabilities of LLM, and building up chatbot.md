Today I finished the course of how to write proper and efficient prompt for engeneering, really insightful !
# Note

### 1.Iterative Prompt Development: Idea - Implementation - Result - Error Analysis 
*	Try to write your prompt nice and clear, then keep reflecting and improving it through out the test.
2.Possible problems and solutions:
*	Text too long — set words limitation 
*	Wrong focus — point the focus out for it
*	Dimension needed — ask it to extract information and organize it in a table (even in required format) 

## CAPABILIITIES. 

### 1.Summarization: 
*	With word limits
*	With a focus on specific topics
*	Extract focus on topics
*	(conduct a list, then use for loop) For multiple reviews
* Commonly used  to build a dashboard when there are a lot texts and summarize to be efficient. 
*   (想到的运用场景：小说网站书籍推荐；电商平台商品评价；网上餐厅评价）

### 2.Inferring:
*	Recognize sentiment (positive/negative)
*	Identify types of emotions
*	Identify a specific type of emotions
*	Extract product and company name
* Can also: Combine the above and output in specific format
*	Extract topics (can build up alert based on topics) 
* (感觉很适合剧评呀，尤其是情绪提取这一块很适合剧评影评的总结与分类）

### 3.Transforming:
*	Translation (identify language; formal / informal way) 
*Universal translator for multinational company with multilingual staffs 

* 	Tone transformation
*	Format translation
*	Spell and grammar check (spoken to written expression)

### 4.Expanding: 
*	Generating personalized responses (based on summarize&infer, use transforming skills)
*	Remember to point out that the response is AI-generated. 
*	Temperature: vary the randomness of the LLM’s response.

## Application:

### 1.Custom Chatbot
*	Input: messages, prompt, model, temperature, and call API of the model to create responses) 
*	Three kind of messages: 
		System: Set the behavior
		Assistant: Chat model response
		User: The user’s message 
*	The assistant cannot remember anything that’s not in the message, so LLM is good for single task, but needs input of several messages to make it really ‘chattable’.

### 2.Order Bot
*	Collect messages: keep appending context with role and content that can be given back to the model each time. 
*	Use [Panel] library to build up a GUI 
*	Can also ask to summary the messages. 

### 3.Codes used 
*	def get_completion_from_messages(messages, model="gpt-4.1-mini", temperature=0):
    *response = openai.ChatCompletion.create(
        *model=model,
        *messages=messages,
        *temperature=temperature, # this is the degree of randomness of the model's output
    *)
    *return response.choices[0].message["content"]
* 之后还是要改成自己用的模型API
