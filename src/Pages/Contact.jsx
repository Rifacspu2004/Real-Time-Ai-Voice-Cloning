import React from "react";

const Contact = () => {
  return (
    <section className="max-w-2xl mx-auto bg-gray-50 rounded-xl shadow-md p-10 mt-16 mb-16 text-gray-900">
      <header className="mb-8 text-center">
        <h1 className="text-4xl font-bold mb-3">Contact VoiceChangerX</h1>
        <p className="text-gray-600 text-base max-w-lg mx-auto">
          Questions or feedback? Reach out to us anytime. We’re here to help!
        </p>
      </header>

      <div className="space-y-8">

        {/* Support */}
        <div className="bg-white rounded-lg p-6 shadow-sm">
          <h2 className="text-2xl font-semibold mb-3">Customer Support</h2>
          <p className="text-gray-700 mb-3">
            Need help with the app? Contact our support team.
          </p>
          <p className="text-gray-900 text-lg">
            <strong>Email:</strong>{" "}
            <a href="mailto:support@voicechangerx.com" className="text-blue-600 underline hover:text-blue-800">
              support@voicechangerx.com
            </a>
          </p>
          <p className="text-gray-900 text-lg mt-1">
            <strong>Phone:</strong> +1 (555) 987-6543
          </p>
        </div>

        {/* Business */}
        <div className="bg-white rounded-lg p-6 shadow-sm">
          <h2 className="text-2xl font-semibold mb-3">Business Inquiries</h2>
          <p className="text-gray-700 mb-3">
            For partnerships and collaborations.
          </p>
          <p className="text-gray-900 text-lg">
            <strong>Email:</strong>{" "}
            <a href="mailto:business@voicechangerx.com" className="text-blue-600 underline hover:text-blue-800">
              business@voicechangerx.com
            </a>
          </p>
        </div>

        {/* Social */}
        <div className="bg-white rounded-lg p-6 shadow-sm">
          <h2 className="text-2xl font-semibold mb-3">Follow Us</h2>
          <ul className="flex space-x-8 text-blue-600 text-lg">
            <li>
              <a
                href="https://facebook.com/voicechangerx"
                target="_blank"
                rel="noopener noreferrer"
                className="hover:text-blue-800"
              >
                Facebook
              </a>
            </li>
            <li>
              <a
                href="https://twitter.com/voicechangerx"
                target="_blank"
                rel="noopener noreferrer"
                className="hover:text-blue-800"
              >
                Twitter
              </a>
            </li>
            <li>
              <a
                href="https://instagram.com/voicechangerx"
                target="_blank"
                rel="noopener noreferrer"
                className="hover:text-blue-800"
              >
                Instagram
              </a>
            </li>
            <li>
              <a
                href="https://linkedin.com/company/voicechangerx"
                target="_blank"
                rel="noopener noreferrer"
                className="hover:text-blue-800"
              >
                LinkedIn
              </a>
            </li>
          </ul>
        </div>
      </div>

      <footer className="mt-12 text-center text-gray-500 text-sm">
        &copy; {new Date().getFullYear()} VoiceChangerX. All rights reserved.
      </footer>
    </section>
  );
};

export default Contact;
