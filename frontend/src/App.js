import "@/App.css";
import { BrowserRouter, Routes, Route } from "react-router-dom";
import UploadPage from "./UploadPage";

function App() {
  return (
    <div className="App">
      <BrowserRouter>
        <Routes>
          <Route path="/" element={<UploadPage />} />
        </Routes>
      </BrowserRouter>
    </div>
  );
}

export default App;
