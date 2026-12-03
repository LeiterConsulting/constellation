import { expect, it } from 'vitest';
import { splunkDefault } from './splunkDefault';

it('unwraps a Splunk CommonJS export without changing the component', () => {
  const component = { render: () => null };
  const wrapped = Object.defineProperty({ default: component }, '__esModule', { value: true });
  expect(splunkDefault(wrapped)).toBe(component);
  expect(splunkDefault(component)).toBe(component);
});

it('preserves objects without a module marker or default export', () => {
  const component = { default: 'component option' };
  const namedExports = { __esModule: true, item: {} };
  expect(splunkDefault(component)).toBe(component);
  expect(splunkDefault(namedExports)).toBe(namedExports);
});
