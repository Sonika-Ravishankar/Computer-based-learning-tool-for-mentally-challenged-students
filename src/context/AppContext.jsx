import React, {
  createContext,
  useContext,
  useEffect,
  useMemo,
  useState
} from "react";

const AppContext = createContext(null);

const initialProgress = {
  alphabets: {
    completed: 4,
    total: 26,
    score: 80
  },
  numbers: {
    completed: 5,
    total: 10,
    score: 90
  },
  colours: {
    completed: 3,
    total: 8,
    score: 75
  },
  objects: {
    completed: 2,
    total: 10,
    score: 70
  }
};

export function AppProvider({ children }) {
  const [user, setUser] = useState(() => {
    try {
      return JSON.parse(
        localStorage.getItem("brightsteps-user")
      ) || null;
    } catch {
      return null;
    }
  });

  const [progress, setProgress] = useState(() => {
    try {
      return JSON.parse(
        localStorage.getItem("brightsteps-progress")
      ) || initialProgress;
    } catch {
      return initialProgress;
    }
  });

  const [settings, setSettings] = useState(() => {
    try {
      return JSON.parse(
        localStorage.getItem("brightsteps-settings")
      ) || {
        font: "normal",
        contrast: false,
        audio: true,
        simple: false
      };
    } catch {
      return {
        font: "normal",
        contrast: false,
        audio: true,
        simple: false
      };
    }
  });

  useEffect(() => {
    localStorage.setItem(
      "brightsteps-user",
      JSON.stringify(user)
    );
  }, [user]);

  useEffect(() => {
    localStorage.setItem(
      "brightsteps-progress",
      JSON.stringify(progress)
    );
  }, [progress]);

  useEffect(() => {
    localStorage.setItem(
      "brightsteps-settings",
      JSON.stringify(settings)
    );
  }, [settings]);

  const completeActivity = (category, score = 100) => {
    setProgress((prev) => {
      const old = prev[category] || {
        completed: 0,
        total: 10,
        score: 0
      };

      return {
        ...prev,
        [category]: {
          ...old,
          completed: Math.min(
            old.total,
            old.completed + 1
          ),
          score: Math.round(
            (old.score + score) / 2
          )
        }
      };
    });
  };

  const value = useMemo(
    () => ({
      user,
      setUser,
      progress,
      setProgress,
      settings,
      setSettings,
      completeActivity
    }),
    [user, progress, settings]
  );

  return (
    <AppContext.Provider value={value}>
      {children}
    </AppContext.Provider>
  );
}

export const useApp = () => useContext(AppContext);