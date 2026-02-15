export interface ChatMessage {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  timestamp: number;
}

export interface ChatConversation {
  id: string;
  title: string;
  messages: ChatMessage[];
  createdAt: number;
  updatedAt: number;
}

export function getChatConversations(userId: string): ChatConversation[] {
  const conversations = localStorage.getItem(`conversations_${userId}`);
  return conversations ? JSON.parse(conversations) : [];
}

export function saveChatConversation(userId: string, conversation: ChatConversation) {
  const conversations = getChatConversations(userId);
  const index = conversations.findIndex(c => c.id === conversation.id);
  
  if (index >= 0) {
    conversations[index] = conversation;
  } else {
    conversations.push(conversation);
  }
  
  localStorage.setItem(`conversations_${userId}`, JSON.stringify(conversations));
}

export function deleteChatConversation(userId: string, conversationId: string) {
  const conversations = getChatConversations(userId);
  const filtered = conversations.filter(c => c.id !== conversationId);
  localStorage.setItem(`conversations_${userId}`, JSON.stringify(filtered));
}

export function generateMockResponse(userMessage: string, language: 'en' | 'hi'): string {
  const responses = {
    en: [
      "That's a great question! Let me help you understand this concept better. Based on what you've asked, here are the key points to remember...",
      "Excellent! You're making progress. To build on what you know, let's break this down into smaller steps...",
      "I see you're interested in this topic. Let me provide you with a practical example that will help you grasp this better...",
      "Good thinking! Here's how you can approach this problem: First, identify the key components, then work through them systematically...",
    ],
    hi: [
      "यह एक बहुत अच्छा प्रश्न है! मुझे आपको इस अवधारणा को बेहतर तरीके से समझने में मदद करने दीजिए। आपने जो पूछा है, उसके आधार पर, यहाँ याद रखने योग्य मुख्य बिंदु हैं...",
      "बहुत अच्छा! आप प्रगति कर रहे हैं। आप जो जानते हैं उसके आधार पर, आइए इसे छोटे चरणों में विभाजित करें...",
      "मैं देख रहा हूँ कि आप इस विषय में रुचि रखते हैं। मुझे आपको एक व्यावहारिक उदाहरण प्रदान करने दीजिए जो आपको इसे बेहतर तरीके से समझने में मदद करेगा...",
      "अच्छी सोच! यहाँ बताया गया है कि आप इस समस्या से कैसे संपर्क कर सकते हैं: सबसे पहले, मुख्य घटकों की पहचान करें, फिर उन्हें व्यवस्थित रूप से काम करें...",
    ],
  };

  const responseList = responses[language];
  const randomResponse = responseList[Math.floor(Math.random() * responseList.length)];
  
  return randomResponse + (language === 'en' 
    ? ' Make sure to practice these concepts regularly to reinforce your learning.'
    : ' इन अवधारणाओं को नियमित रूप से अभ्यास करना सुनिश्चित करें ताकि आपकी सीख को मजबूत किया जा सके।');
}
