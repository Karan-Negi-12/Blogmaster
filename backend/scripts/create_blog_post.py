from blog.models import BlogPost, User

user = User.objects.get(username='karan')

BlogPost.objects.create(
    title='Hello GPT-4o',
    content='GPT-4o is a new model from OpenAI that can process and generate a combination of text, audio, image, and video. It has similar performance to GPT-4 Turbo on English text and code but shows significant improvement in non-English languages. It is also faster and 50% cheaper in the API. GPT-4o has enhanced vision and audio understanding capabilities compared to previous models. Previously, the voice mode in ChatGPT used a pipeline of three models, which resulted in an average latency of 2.8 seconds for GPT-3.5 and 5.4 seconds for GPT-4. This setup also meant that the model couldn\'t directly observe tone, multiple speakers, or background noises, and couldn\'t produce laughter, singing, or express emotions. GPT-4o, however, is a single end-to-end model trained across text, vision, and audio, allowing it to process all inputs and outputs with the same neural network. GPT-4o\'s text and image capabilities are being rolled out in ChatGPT, and it will be available in the free tier and to Plus users with higher message limits. A new version of Voice Mode with GPT-4o will be available in alpha within ChatGPT Plus in the coming weeks. Developers can access GPT-4o in the API as a text and vision model, and it is twice as fast, half the price, and has five times higher rate limits than GPT-4 Turbo. Support for the new audio and video capabilities will be launched for a small group of trusted partners in the API in the coming weeks.',
    author=user
)

