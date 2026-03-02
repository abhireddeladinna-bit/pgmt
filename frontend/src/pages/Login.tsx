import React, { useState } from 'react';
import { Form, Input, Button, Card, message, Row, Col } from 'antd';
import { PhoneOutlined, IdcardOutlined, UserOutlined } from '@ant-design/icons';
import axios from 'axios';
import { useNavigate } from 'react-router-dom';
import '../styles/Login.css';

interface LoginFormValues {
  phone: string;
  name: string;
  aadhar: string;
}

function Login() {
  const [form] = Form.useForm();
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();

  const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

  const handleLogin = async (values: LoginFormValues) => {
    setLoading(true);
    try {
      const response = await axios.post(`${API_URL}/api/auth/login`, {
        phone: values.phone,
        name: values.name || 'User',
        aadhar: values.aadhar || '',
      });
      localStorage.setItem('user', JSON.stringify(response.data));
      message.success('Login successful!');
      navigate('/home');
    } catch (error) {
      message.error('Login failed. Please try again.');
      console.error(error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="login-container">
      <Row justify="center" align="middle" style={{ minHeight: '100vh' }}>
        <Col xs={24} sm={20} md={12} lg={8}>
          <Card
            title="PGMT Login"
            bordered={false}
            style={{
              boxShadow: '0 4px 12px rgba(0, 0, 0, 0.1)',
              borderRadius: '8px',
            }}
          >
            <Form
              form={form}
              layout="vertical"
              onFinish={handleLogin}
              autoComplete="off"
            >
              <Form.Item
                label="Phone Number"
                name="phone"
                rules={[
                  { required: true, message: 'Please enter your phone number' },
                  { pattern: /^[0-9]{10}$/, message: 'Please enter a valid 10-digit phone number' },
                ]}
              >
                <Input
                  prefix={<PhoneOutlined />}
                  placeholder="10-digit phone number"
                  type="tel"
                />
              </Form.Item>

              <Form.Item
                label="Name"
                name="name"
                rules={[{ required: true, message: 'Please enter your name' }]}
              >
                <Input
                  prefix={<UserOutlined />}
                  placeholder="Full name"
                />
              </Form.Item>

              <Form.Item
                label="Aadhar Number"
                name="aadhar"
                rules={[
                  { required: true, message: 'Please enter your Aadhar number' },
                  { pattern: /^[0-9]{12}$/, message: 'Please enter a valid 12-digit Aadhar number' },
                ]}
              >
                <Input
                  prefix={<IdcardOutlined />}
                  placeholder="12-digit Aadhar number"
                  type="password"
                />
              </Form.Item>

              <Form.Item>
                <Button
                  type="primary"
                  htmlType="submit"
                  block
                  loading={loading}
                  size="large"
                >
                  Login
                </Button>
              </Form.Item>

              <div style={{ textAlign: 'center', color: '#666', fontSize: '12px' }}>
                <p>Default Admin: Phone: 9999999999, Name: Admin, Aadhar: 123456789012</p>
              </div>
            </Form>
          </Card>
        </Col>
      </Row>
    </div>
  );
}

export default Login;
