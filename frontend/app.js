function chatApp() {
    return {
        userInput: '',
        messages: [
            { id: 1, role: 'assistant', text: 'Hello! I am your Product Intelligence Assistant. What kind of engineering or product components are you looking for today?' }
        ],
        loading: false,
        apiBase: 'http://localhost:8000',

        init() {
            this.scrollToBottom();
        },

        async sendMessage() {
            if (!this.userInput.trim() || this.loading) return;

            const userText = this.userInput;
            this.userInput = '';

            // Add user message
            this.messages.push({
                id: Date.now(),
                role: 'user',
                text: userText
            });

            this.loading = true;
            this.scrollToBottom();

            try {
                const response = await fetch(`${this.apiBase}/chat`, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ message: userText })
                });

                if (!response.ok) throw new Error('API Error');

                const data = await response.json();

                // Add assistant response
                this.messages.push({
                    id: Date.now() + 1,
                    role: 'assistant',
                    text: data.text,
                    products: data.products || []
                });

            } catch (error) {
                console.error('Error:', error);
                this.messages.push({
                    id: Date.now() + 1,
                    role: 'assistant',
                    text: 'Sorry, I encountered an error while searching for products. Please check your connection and try again.'
                });
            } finally {
                this.loading = false;
                this.scrollToBottom();
            }
        },

        formatPrice(price, currency) {
            if (!price) return 'N/A';
            return new Intl.NumberFormat('en-US', {
                style: 'currency',
                currency: currency || 'USD'
            }).format(price);
        },

        scrollToBottom() {
            setTimeout(() => {
                const box = document.getElementById('chat-box');
                box.scrollTop = box.scrollHeight;
            }, 100);
        }
    }
}
