export interface Course {
  id: string;
  title: string;
  titleHi: string;
  description: string;
  descriptionHi: string;
  icon: string;
  modules: Module[];
  difficulty: 'beginner' | 'intermediate' | 'advanced';
}

export interface Module {
  id: string;
  title: string;
  titleHi: string;
  lessons: Lesson[];
}

export interface Lesson {
  id: string;
  title: string;
  titleHi: string;
  content: string;
  contentHi: string;
  duration: number;
}

export interface UserProgress {
  userId: string;
  courseId: string;
  completedLessons: string[];
  totalLessons: number;
  progressPercentage: number;
  lastAccessedAt: number;
}

export const COURSES: Course[] = [
  {
    id: 'web-dev',
    title: 'Web Development Basics',
    titleHi: 'वेब विकास मूल बातें',
    description: 'Learn HTML, CSS, and JavaScript fundamentals to build responsive websites.',
    descriptionHi: 'HTML, CSS, और JavaScript की बुनियादी बातें सीखें और उत्तरदायी वेबसाइटें बनाएं।',
    icon: '🌐',
    difficulty: 'beginner',
    modules: [
      {
        id: 'html-basics',
        title: 'HTML Fundamentals',
        titleHi: 'HTML की बुनियादी बातें',
        lessons: [
          {
            id: 'html-intro',
            title: 'Introduction to HTML',
            titleHi: 'HTML का परिचय',
            content: 'HTML is the markup language used to create web pages. Learn about tags, elements, and attributes.',
            contentHi: 'HTML वेब पृष्ठ बनाने के लिए उपयोग की जाने वाली मार्कअप भाषा है। टैग, तत्वों और विशेषताओं के बारे में जानें।',
            duration: 15,
          },
          {
            id: 'html-structure',
            title: 'HTML Document Structure',
            titleHi: 'HTML दस्तावेज़ संरचना',
            content: 'Understand the basic structure of HTML documents including head, body, and meta tags.',
            contentHi: 'Head, body, और meta tags सहित HTML दस्तावेज़ की बुनियादी संरचना को समझें।',
            duration: 20,
          },
        ],
      },
      {
        id: 'css-basics',
        title: 'CSS Styling',
        titleHi: 'CSS स्टाइलिंग',
        lessons: [
          {
            id: 'css-intro',
            title: 'Introduction to CSS',
            titleHi: 'CSS का परिचय',
            content: 'Learn how to style HTML elements using CSS selectors, properties, and values.',
            contentHi: 'CSS selectors, properties, और values का उपयोग करके HTML तत्वों को स्टाइल करना सीखें।',
            duration: 20,
          },
        ],
      },
    ],
  },
  {
    id: 'data-science',
    title: 'Data Science Fundamentals',
    titleHi: 'डेटा विज्ञान की बुनियादी बातें',
    description: 'Introduction to data analysis, visualization, and basic machine learning concepts.',
    descriptionHi: 'डेटा विश्लेषण, विज़ुअलाइज़ेशन और बुनियादी मशीन लर्निंग अवधारणाओं का परिचय।',
    icon: '📊',
    difficulty: 'intermediate',
    modules: [
      {
        id: 'pandas-intro',
        title: 'Data Manipulation with Pandas',
        titleHi: 'Pandas के साथ डेटा हेराफेरी',
        lessons: [
          {
            id: 'pandas-basics',
            title: 'Pandas Basics',
            titleHi: 'Pandas की बुनियादी बातें',
            content: 'Learn how to load, clean, and manipulate data using the pandas library.',
            contentHi: 'Pandas लाइब्रेरी का उपयोग करके डेटा लोड करना, साफ करना और हेराफेरी करना सीखें।',
            duration: 30,
          },
        ],
      },
      {
        id: 'visualization',
        title: 'Data Visualization',
        titleHi: 'डेटा विज़ुअलाइज़ेशन',
        lessons: [
          {
            id: 'matplotlib',
            title: 'Matplotlib and Visualization',
            titleHi: 'Matplotlib और विज़ुअलाइज़ेशन',
            content: 'Create beautiful charts and graphs to visualize your data insights.',
            contentHi: 'अपनी डेटा अंतर्दृष्टि को विज़ुअलाइज़ करने के लिए सुंदर चार्ट और ग्राफ़ बनाएं।',
            duration: 25,
          },
        ],
      },
    ],
  },
  {
    id: 'digital-marketing',
    title: 'Digital Marketing Essentials',
    titleHi: 'डिजिटल मार्केटिंग अनिवार्यताएं',
    description: 'Master SEO, social media marketing, and content strategy for your business.',
    descriptionHi: 'अपने व्यवसाय के लिए SEO, सोशल मीडिया मार्केटिंग और सामग्री रणनीति में महारत हासिल करें।',
    icon: '📱',
    difficulty: 'beginner',
    modules: [
      {
        id: 'seo-basics',
        title: 'SEO Fundamentals',
        titleHi: 'SEO की बुनियादी बातें',
        lessons: [
          {
            id: 'seo-intro',
            title: 'What is SEO?',
            titleHi: 'SEO क्या है?',
            content: 'Learn about search engine optimization and how to improve your website visibility.',
            contentHi: 'खोज इंजन अनुकूलन के बारे में जानें और अपनी वेबसाइट दृश्यता में सुधार करें।',
            duration: 20,
          },
        ],
      },
    ],
  },
  {
    id: 'business-skills',
    title: 'Business Communication',
    titleHi: 'व्यवसायिक संचार',
    description: 'Develop professional writing, presentation, and leadership skills.',
    descriptionHi: 'व्यावसायिक लेखन, प्रस्तुति और नेतृत्व कौशल विकसित करें।',
    icon: '💼',
    difficulty: 'beginner',
    modules: [
      {
        id: 'writing',
        title: 'Professional Writing',
        titleHi: 'व्यावसायिक लेखन',
        lessons: [
          {
            id: 'email-writing',
            title: 'Effective Email Communication',
            titleHi: 'प्रभावी ईमेल संचार',
            content: 'Master the art of writing professional emails that get results.',
            contentHi: 'व्यावसायिक ईमेल लिखने की कला में महारत हासिल करें जो परिणाम देते हैं।',
            duration: 15,
          },
        ],
      },
    ],
  },
];

export function getUserProgress(userId: string, courseId: string): UserProgress {
  const progress = localStorage.getItem(`progress_${userId}_${courseId}`);
  if (progress) {
    return JSON.parse(progress);
  }

  const course = COURSES.find((c) => c.id === courseId);
  const totalLessons = course?.modules.reduce((sum, m) => sum + m.lessons.length, 0) || 0;

  return {
    userId,
    courseId,
    completedLessons: [],
    totalLessons,
    progressPercentage: 0,
    lastAccessedAt: Date.now(),
  };
}

export function saveUserProgress(progress: UserProgress) {
  const totalLessons = progress.totalLessons;
  const completedCount = progress.completedLessons.length;
  progress.progressPercentage = totalLessons > 0 ? Math.round((completedCount / totalLessons) * 100) : 0;
  progress.lastAccessedAt = Date.now();
  
  localStorage.setItem(`progress_${progress.userId}_${progress.courseId}`, JSON.stringify(progress));
}

export function completeLesson(userId: string, courseId: string, lessonId: string) {
  const progress = getUserProgress(userId, courseId);
  if (!progress.completedLessons.includes(lessonId)) {
    progress.completedLessons.push(lessonId);
  }
  saveUserProgress(progress);
}
