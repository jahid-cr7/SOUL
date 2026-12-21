import { initializeApp } from 'firebase/app';
import { getAuth } from 'firebase/auth';
import { getFirestore } from 'firebase/firestore';

const config = {
  apiKey: import.meta.env.VITE_FIREBASE_API_KEY || '',
  authDomain: import.meta.env.VITE_FIREBASE_AUTH_DOMAIN || 'dating-apps-85d32.firebaseapp.com',
  projectId: import.meta.env.VITE_FIREBASE_PROJECT_ID || 'dating-apps-85d32',
  storageBucket: import.meta.env.VITE_FIREBASE_STORAGE_BUCKET || 'dating-apps-85d32.firebasestorage.app',
  messagingSenderId: import.meta.env.VITE_FIREBASE_MESSAGING_SENDER_ID || '257095262667',
  appId: import.meta.env.VITE_FIREBASE_APP_ID || '1:257095262667:web:8fb3f660ce5a77a353164e',
};
const firebaseApp = config.apiKey ? initializeApp(config) : null;
export const auth = firebaseApp ? getAuth(firebaseApp) : null;
export const db = firebaseApp ? getFirestore(firebaseApp) : null;

