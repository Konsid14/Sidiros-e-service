import { useState } from "react";
import { Card, CardContent } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";

export default function ChatApp() {
  const [step, setStep] = useState(1);
  const [employee, setEmployee] = useState("");
  const [message, setMessage] = useState("");
  const [phone, setPhone] = useState("");
  const [email, setEmail] = useState("");

  return (
    <div className="flex items-center justify-center min-h-screen bg-gray-100 p-4">
      <Card className="w-full max-w-md shadow-xl rounded-2xl">
        <CardContent className="p-4 space-y-4">
          <h1 className="text-xl font-bold text-center">Sidiros e-service</h1>

          {step === 1 && (
            <div className="space-y-2">
              <p>Select employee:</p>
              {["Andreas", "Evi", "Tasos", "Alexandros"].map((emp) => (
                <Button
                  key={emp}
                  className="w-full"
                  onClick={() => {
                    setEmployee(emp);
                    setStep(2);
                  }}
                >
                  {emp}
                </Button>
              ))}
            </div>
          )}

          {step === 2 && (
            <div className="space-y-2">
              <p>Why do you need help?</p>
              <Input
                value={message}
                onChange={(e) => setMessage(e.target.value)}
                placeholder="Describe your issue"
              />
              <Button onClick={() => setStep(3)}>Next</Button>
            </div>
          )}

          {step === 3 && (
            <div className="space-y-2">
              <p>Your phone:</p>
              <Input
                value={phone}
                onChange={(e) => setPhone(e.target.value)}
                placeholder="Phone number"
              />

              <p>Your email:</p>
              <Input
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder="Email"
              />

              <Button onClick={() => setStep(4)}>Send</Button>
            </div>
          )}

          {step === 4 && (
            <div className="text-center space-y-2">
              <p className="font-semibold">Message Sent!</p>
              <p>{employee} will contact you soon.</p>
              <p className="text-sm text-gray-500">
                Issue: {message}
              </p>
              <p className="text-sm text-gray-500">Phone: {phone}</p>
              <p className="text-sm text-gray-500">Email: {email}</p>

              <Button onClick={() => window.location.reload()}>
                New Request
              </Button>
            </div>
          )}
        </CardContent>
      </Card>
    </div>
  );
}
